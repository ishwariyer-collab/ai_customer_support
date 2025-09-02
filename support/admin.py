from django.contrib import admin
from .models import Ticket, Response

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('title', 'customer', 'category', 'status', 'created_at', 'assigned_to')
    list_filter = ('status', 'category', 'created_at')
    search_fields = ('title', 'description', 'customer__username')
    raw_id_fields = ('customer', 'assigned_to')
    date_hierarchy = 'created_at'

@admin.register(Response)
class ResponseAdmin(admin.ModelAdmin):
    list_display = ('ticket', 'responder', 'is_ai_generated', 'internal_note', 'created_at')
    list_filter = ('is_ai_generated', 'internal_note', 'created_at')
    search_fields = ('message', 'ticket__title', 'responder__username')
    raw_id_fields = ('ticket', 'responder')
