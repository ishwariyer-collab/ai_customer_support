from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.db import connections
from django.db.utils import OperationalError
from django.views.decorators.http import require_http_methods
from .models import Ticket, Response
from .forms import TicketForm, ResponseForm, UserRegistrationForm
from .services import AIService

def health_check(request):
    """
    Health check endpoint for Docker container
    """
    try:
        # Check database connection
        db_conn = connections['default']
        db_conn.cursor()
        return HttpResponse("OK", status=200)
    except OperationalError:
        return HttpResponse("Database unhealthy", status=500)

def register_view(request):
    #...
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('support:dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'support/register.html', {'form': form})

def is_staff(user):
    return user.is_staff

def login_view(request):
    if request.user.is_authenticated:
        return redirect('support:dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'support:dashboard')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'support/login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('support:login')

@login_required
def dashboard(request):
    if request.user.is_staff:
        tickets = Ticket.objects.all()
        template = 'support/dashboard.html'
    else:
        tickets = Ticket.objects.filter(customer=request.user)
        template = 'support/customer_tickets.html'
    
    context = {
        'tickets': tickets,
        'new_ticket_form': TicketForm(),
    }
    return render(request, template, context)

@login_required
def customer_tickets(request):
    tickets = Ticket.objects.filter(customer=request.user)
    return render(request, 'support/customer_tickets.html', {'tickets': tickets})

@login_required
def create_ticket(request):
    # Prevent staff from creating tickets
    if request.user.is_staff:
        messages.error(request, 'Staff members cannot create support tickets.')
        return redirect('support:dashboard')

    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.customer = request.user
            ticket.save()
            messages.success(request, 'Ticket created successfully.')
            return redirect('support:ticket_detail', ticket_id=ticket.id)
    else:
        form = TicketForm()
    
    return render(request, 'support/create_ticket.html', {'form': form})

@login_required
def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    # Check permissions
    if not request.user.is_staff and ticket.customer != request.user:
        messages.error(request, 'You do not have permission to view this ticket.')
        return redirect('support:dashboard')
    
    # Show all non-internal responses to everyone, and internal notes only to staff
    if request.user.is_staff:
        responses = ticket.responses.all().order_by('created_at')
    else:
        responses = ticket.responses.filter(internal_note=False).order_by('created_at')
    
    # Both staff and ticket owner can respond
    response_form = ResponseForm() if (request.user.is_staff or request.user == ticket.customer) else None
    
    context = {
        'ticket': ticket,
        'responses': responses,
        'form': response_form,
        'can_resolve': request.user.is_staff or (request.user == ticket.customer and ticket.status == 'waiting'),
    }
    return render(request, 'support/ticket_detail.html', context)

from django.views.decorators.csrf import ensure_csrf_cookie

import logging

logger = logging.getLogger(__name__)

@login_required
@user_passes_test(is_staff)
def generate_ai_response(request, ticket_id):
    """Handle AI response generation for a ticket."""
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    # GET request shows the AI response interface
    if request.method == 'GET':
        return render(request, 'support/ai_response.html', {'ticket': ticket})
    
    # POST request generates the AI response
    if request.method == 'POST':
        try:
            ai_service = AIService()
            response_text = ai_service.generate_response(ticket)
            
            return JsonResponse({
                'success': True,
                'response': response_text
            })
        except Exception as e:
            logger.error(f"AI response generation failed: {str(e)}")
            return JsonResponse({
                'success': False,
                'error': str(e)
            }, status=500)

@login_required
def add_response(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    # Check permissions
    if not (request.user.is_staff or request.user == ticket.customer):
        messages.error(request, 'You do not have permission to respond to this ticket.')
        return redirect('support:dashboard')
    
    if request.method == 'POST':
        form = ResponseForm(request.POST)
        if form.is_valid():
            response = form.save(commit=False)
            response.ticket = ticket
            response.responder = request.user
            
            # Only staff can create AI-generated or internal notes
            if request.user.is_staff:
                response.is_ai_generated = request.POST.get('is_ai_generated') == 'true'
                response.internal_note = form.cleaned_data.get('internal_note', False)
            else:
                response.is_ai_generated = False
                response.internal_note = False
            
            response.save()
            
            # Update ticket status based on who responded
            if not response.internal_note:
                if request.user == ticket.customer:
                    # If customer responds, set status to in_progress
                    ticket.status = 'in_progress'
                else:
                    # If staff responds, set status to waiting
                    ticket.status = 'waiting'
                ticket.save()
            
            messages.success(request, 'Response added successfully.')
            return redirect('support:ticket_detail', ticket_id=ticket.id)
    
    messages.error(request, 'Error adding response.')
    return redirect('support:ticket_detail', ticket_id=ticket.id)

@login_required
def update_ticket_status(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    # Check permissions
    if not (request.user.is_staff or request.user == ticket.customer):
        messages.error(request, 'You do not have permission to update this ticket.')
        return redirect('support:dashboard')
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in [status[0] for status in Ticket.STATUS_CHOICES]:
            # Staff can change to any status
            if request.user.is_staff:
                ticket.status = new_status
            # Customer can only mark as resolved when status is 'waiting'
            elif request.user == ticket.customer and ticket.status == 'waiting' and new_status == 'resolved':
                ticket.status = new_status
            else:
                messages.error(request, 'Invalid status change.')
                return redirect('support:ticket_detail', ticket_id=ticket.id)
            
            ticket.save()
            messages.success(request, f'Ticket marked as {ticket.get_status_display()}.')
        else:
            messages.error(request, 'Invalid status.')
    
    return redirect('support:ticket_detail', ticket_id=ticket.id)
