from django.db import transaction
from django.utils import timezone

from events.models import Event
from registrations.models import Registration


@transaction.atomic
def register_student(student, event_id):

    # دریافت رویداد از پایگاه داده
    event = Event.objects.select_for_update().get(id=event_id)

    # جلوگیری از ثبت نام در رویداد لغوشده
    if event.is_cancelled:
        raise ValueError("This event has been cancelled.")

    # جلوگیری از ثبت نام بعد از شروع رویداد
    if event.start_time <= timezone.now():
        raise ValueError("Registration is closed.")

    # بررسی نقش کاربر
    if student.role != 'STUDENT':
        raise ValueError("Only students can register.")

    # بررسی ثبت نام قبلی
    registration = Registration.objects.filter(
        student=student,
        event=event
    ).first()

    if registration and registration.status != Registration.Status.CANCELLED:
        raise ValueError("You are already registered.")

    # شمارش ثبت نام های قطعی
    confirmed_count = Registration.objects.filter(
        event=event,
        status=Registration.Status.CONFIRMED
    ).count()

    # تعیین وضعیت بر اساس ظرفیت
    if confirmed_count < event.capacity:
        status = Registration.Status.CONFIRMED
    else:
        status = Registration.Status.WAITING

    # فعال کردن مجدد ثبت نام قبلی یا ایجاد ثبت نام جدید
    if registration:
        registration.status = status
        registration.registered_at = timezone.now()
        registration.save(
            update_fields=['status', 'registered_at']
        )
    else:
        registration = Registration.objects.create(
            student=student,
            event=event,
            status=status
        )

    return registration


@transaction.atomic
def cancel_registration(registration_id, student):

    # پیدا کردن ثبت نام متعلق به همین دانشجو
    registration = Registration.objects.select_for_update().get(
        id=registration_id,
        student=student
    )

    # دریافت رویداد
    event = Event.objects.select_for_update().get(
        id=registration.event_id
    )

    # جلوگیری از لغو بعد از شروع رویداد
    if event.start_time <= timezone.now():
        raise ValueError("Cancellation is closed.")

    # جلوگیری از لغو مجدد
    if registration.status == Registration.Status.CANCELLED:
        raise ValueError("Registration is already cancelled.")

    # بررسی وضعیت قبلی ثبت نام
    was_confirmed = (
        registration.status == Registration.Status.CONFIRMED
    )

    # لغو ثبت نام
    registration.status = Registration.Status.CANCELLED
    registration.save(update_fields=['status'])

    # اگر ثبت نام قطعی لغو شده، نفر اول صف انتظار ارتقا پیدا کند
    if was_confirmed:

        next_registration = Registration.objects.filter(
            event=event,
            status=Registration.Status.WAITING
        ).order_by('registered_at', 'id').first()

        if next_registration:
            next_registration.status = Registration.Status.CONFIRMED
            next_registration.save(update_fields=['status'])

    return registration