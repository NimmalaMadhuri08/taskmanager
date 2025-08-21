from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "status", "assigned_to", "created_at")
    list_filter = ("status", "created_at", "assigned_to")
    search_fields = ("title", "assigned_to__username")
    ordering = ("-created_at",)

