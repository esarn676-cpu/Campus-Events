from django.db import transaction
from django.db.models import Q

from .models import Event
from registrations.models import Registration


def get_public_events(search_query='', category=''):
    events = Event.objects.filter(is_cancelled=False)

    if search_query:
        events = events.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(location__icontains=search_query)
        )

    if category:
        events = events.filter(category__icontains=category)

    return events.order_by('start_time')


def create_event(organizer, event_data):
    event = Event.objects.create(
        organizer=organizer,
        **event_data
    )

    return event


def get_organizer_events(organizer):
    return Event.objects.filter(
        organizer=organizer
    ).order_by('-created_at')


@transaction.atomic
def update_event(organizer, event_id, event_data):

    event = Event.objects.select_for_update().get(
        id=event_id,
        organizer=organizer
    )

    confirmed_count = Registration.objects.filter(
        event=event,
        status=Registration.Status.CONFIRMED
    ).count()

    if event_data['capacity'] < confirmed_count:
        raise ValueError(
            'Capacity cannot be lower than confirmed registrations.'
        )

    for field, value in event_data.items():
        setattr(event, field, value)

    event.save()

    return event


@transaction.atomic
def cancel_event(organizer, event_id):

    event = Event.objects.select_for_update().get(
        id=event_id,
        organizer=organizer
    )

    if event.is_cancelled:
        raise ValueError('This event is already cancelled.')

    event.is_cancelled = True
    event.save(update_fields=['is_cancelled'])

    return event


def get_event_participants(organizer, event_id):

    event = Event.objects.get(
        id=event_id,
        organizer=organizer
    )

    registrations = Registration.objects.filter(
        event=event
    ).select_related(
        'student'
    ).order_by('registered_at')

    return event, registrations