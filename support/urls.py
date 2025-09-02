from django.urls import path
from . import views

app_name = 'support'

urlpatterns = [
    path('health/', views.health_check, name='health_check'),
    path('', views.login_view, name='home'),  # Changed root URL to login view
    path('dashboard/', views.dashboard, name='dashboard'),  # Moved dashboard to its own URL
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('tickets/', views.customer_tickets, name='customer_tickets'),
    path('tickets/create/', views.create_ticket, name='create_ticket'),
    path('tickets/<int:ticket_id>/', views.ticket_detail, name='ticket_detail'),
    path('tickets/<int:ticket_id>/ai-response/', views.generate_ai_response, name='generate_ai_response'),
    path('tickets/<int:ticket_id>/respond/', views.add_response, name='add_response'),
    path('tickets/<int:ticket_id>/status/', views.update_ticket_status, name='update_ticket_status'),
    # Also support the URL without the 'tickets/' prefix for compatibility
    path('<int:ticket_id>/ai-response/', views.generate_ai_response, name='generate_ai_response_alt'),
]
