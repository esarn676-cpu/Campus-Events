from django.contrib import admin
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'location',
        'start_time',
        'capacity',
        'organizer',
        'is_cancelled',
    )

    list_filter = ('category', 'is_cancelled')

    search_fields = ('title', 'location')