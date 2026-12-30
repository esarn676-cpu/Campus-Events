from django.db import models
from django.conf import settings


class Registration(models.Model):

    class Status(models.TextChoices):
        CONFIRMED = 'CONFIRMED', 'Confirmed'
        WAITING = 'WAITING', 'Waiting'
        CANCELLED = 'CANCELLED', 'Cancelled'

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='registrations'
    )

    event = models.ForeignKey(
        'events.Event',
        on_delete=models.CASCADE,
        related_name='registrations'
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.CONFIRMED
    )

    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'event'],
                name='unique_student_event_registration'
            )
        ]

        ordering = ['registered_at']

    def __str__(self):
        return f'{self.student.username} - {self.event.title}'