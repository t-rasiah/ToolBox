from django.contrib import admin
from .models import Reservation, Tool, UserProfile

@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "tool_type", "condition")
    list_filter = ("tool_type", "condition", "category")

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("tool", "member", "start_at", "end_at", "status")
    list_filter = ("status", "tool__tool_type")
    search_fields = ("tool__name", "member__username")

admin.site.register(UserProfile)
