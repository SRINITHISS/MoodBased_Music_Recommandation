from django.contrib import admin
from .models import MoodHistory


@admin.register(MoodHistory)
class MoodHistoryAdmin(admin.ModelAdmin):
    list_display = ("mood", "created_at")
    list_filter = ("mood",)
