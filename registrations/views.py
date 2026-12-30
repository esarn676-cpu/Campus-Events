from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import Registration
from .services.registration_service import (
    register_student,
    cancel_registration
)


@login_required
@require_POST
def register_view(request, event_id):

    try:
        registration = register_student(
            request.user,
            event_id
        )

        if registration.status == 'CONFIRMED':
            messages.success(
                request,
                'ثبت نام شما با موفقیت انجام شد.'
            )
        else:
            messages.info(
                request,
                'ظرفیت رویداد تکمیل است. شما در فهرست انتظار قرار گرفتید.'
            )

    except ValueError as error:
        messages.error(request, str(error))

    return redirect('event_detail', event_id=event_id)


@login_required
@require_POST
def cancel_view(request, registration_id):

    try:
        cancel_registration(
            registration_id,
            request.user
        )

        messages.success(
            request,
            'ثبت نام شما با موفقیت لغو شد.'
        )

    except ValueError as error:
        messages.error(request, str(error))

    return redirect('my_events')


@login_required
def my_events_view(request):

    registrations = Registration.objects.filter(
        student=request.user
    ).select_related('event').order_by('-registered_at')

    return render(
        request,
        'registrations/my_events.html',
        {
            'registrations': registrations,
            'now': timezone.now()
        }
    )