from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden, Http404
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .models import Event
from .services import (
    get_public_events,
    create_event,
    get_organizer_events,
    update_event,
    cancel_event,
    get_event_participants
)
from .forms import EventForm


def event_list(request):
    search_query = request.GET.get('search', '')
    category = request.GET.get('category', '')

    events = get_public_events(
        search_query=search_query,
        category=category
    )

    return render(
        request,
        'events/event_list.html',
        {
            'events': events,
            'search_query': search_query,
            'selected_category': category
        }
    )


def event_detail(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        is_cancelled=False
    )

    return render(
        request,
        'events/event_detail.html',
        {'event': event}
    )


@login_required
def create_event_view(request):

    if request.user.role != 'ORGANIZER':
        return HttpResponseForbidden(
            'Only organizers can create events.'
        )

    if request.method == 'POST':
        form = EventForm(request.POST)

        if form.is_valid():
            event = create_event(
                request.user,
                form.cleaned_data
            )

            messages.success(
                request,
                'رویداد با موفقیت ایجاد شد.'
            )

            return redirect(
                'event_detail',
                event_id=event.id
            )

    else:
        form = EventForm()

    return render(
        request,
        'events/event_form.html',
        {'form': form}
    )


@login_required
def organizer_events_view(request):

    if request.user.role != 'ORGANIZER':
        return HttpResponseForbidden(
            'Only organizers can view their events.'
        )

    events = get_organizer_events(request.user)

    return render(
        request,
        'events/organizer_events.html',
        {'events': events}
    )


@login_required
def edit_event_view(request, event_id):

    if request.user.role != 'ORGANIZER':
        return HttpResponseForbidden(
            'Only organizers can edit events.'
        )

    event = get_object_or_404(
        Event,
        id=event_id,
        organizer=request.user
    )

    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)

        if form.is_valid():
            try:
                update_event(
                    request.user,
                    event_id,
                    form.cleaned_data
                )

                messages.success(
                    request,
                    'رویداد با موفقیت ویرایش شد.'
                )

                return redirect('organizer_events')

            except ValueError as error:
                form.add_error('capacity', str(error))

    else:
        form = EventForm(instance=event)

    return render(
        request,
        'events/event_form.html',
        {
            'form': form,
            'event': event
        }
    )


@login_required
@require_POST
def cancel_event_view(request, event_id):

    if request.user.role != 'ORGANIZER':
        return HttpResponseForbidden(
            'Only organizers can cancel events.'
        )

    try:
        cancel_event(
            request.user,
            event_id
        )

        messages.success(
            request,
            'رویداد با موفقیت لغو شد.'
        )

    except Event.DoesNotExist:
        raise Http404

    except ValueError as error:
        messages.error(request, str(error))

    return redirect('organizer_events')


@login_required
def event_participants_view(request, event_id):

    if request.user.role != 'ORGANIZER':
        return HttpResponseForbidden(
            'Only organizers can view participants.'
        )

    try:
        event, registrations = get_event_participants(
            request.user,
            event_id
        )

    except Event.DoesNotExist:
        raise Http404

    return render(
        request,
        'events/event_participants.html',
        {
            'event': event,
            'registrations': registrations
        }
    )