
from django.db import models
from django.conf import settings


class Event(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    category = models.CharField(max_length=100)

    location = models.CharField(max_length=200)

    start_time = models.DateTimeField()

    capacity = models.PositiveIntegerField()

    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='organized_events'
    )

    is_cancelled = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
