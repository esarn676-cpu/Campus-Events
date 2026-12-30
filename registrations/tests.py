from datetime import timedelta

from django.test import TestCase
from django.utils import timezone
from django.contrib.auth import get_user_model

from events.models import Event
from registrations.models import Registration
from registrations.services.registration_service import (
    register_student,
    cancel_registration
)


User = get_user_model()


class RegistrationServiceTest(TestCase):

    def setUp(self):

        self.student = User.objects.create_user(
            username='student1',
            password='test12345',
            role='STUDENT'
        )

        self.organizer = User.objects.create_user(
            username='organizer1',
            password='test12345',
            role='ORGANIZER'
        )

        self.event = Event.objects.create(
            title='برنامه نویسی پایتون',
            description='آموزش برنامه نویسی',
            category='آموزشی',
            location='دانشگاه',
            start_time=timezone.now() + timedelta(days=5),
            capacity=10,
            organizer=self.organizer
        )

    def create_student(self, username):

        return User.objects.create_user(
            username=username,
            password='test12345',
            role='STUDENT'
        )

    def test_register_student_with_available_capacity(self):

        registration = register_student(
            self.student,
            self.event.id
        )

        self.assertEqual(
            registration.status,
            Registration.Status.CONFIRMED
        )

    def test_register_student_when_event_is_full(self):

        self.event.capacity = 1
        self.event.save()

        first_registration = register_student(
            self.student,
            self.event.id
        )

        second_student = self.create_student('student2')

        second_registration = register_student(
            second_student,
            self.event.id
        )

        self.assertEqual(
            first_registration.status,
            Registration.Status.CONFIRMED
        )

        self.assertEqual(
            second_registration.status,
            Registration.Status.WAITING
        )

    def test_cancel_registration_promotes_waiting_student(self):

        self.event.capacity = 1
        self.event.save()

        first_registration = register_student(
            self.student,
            self.event.id
        )

        second_student = self.create_student('student2')

        second_registration = register_student(
            second_student,
            self.event.id
        )

        cancel_registration(
            first_registration.id,
            self.student
        )

        first_registration.refresh_from_db()
        second_registration.refresh_from_db()

        self.assertEqual(
            first_registration.status,
            Registration.Status.CANCELLED
        )

        self.assertEqual(
            second_registration.status,
            Registration.Status.CONFIRMED
        )

    def test_prevent_duplicate_registration(self):

        register_student(
            self.student,
            self.event.id
        )

        with self.assertRaises(ValueError):
            register_student(
                self.student,
                self.event.id
            )

        registration_count = Registration.objects.filter(
            student=self.student,
            event=self.event
        ).count()

        self.assertEqual(registration_count, 1)

    def test_prevent_registration_after_event_start(self):

        self.event.start_time = timezone.now() - timedelta(days=1)
        self.event.save()

        with self.assertRaises(ValueError):
            register_student(
                self.student,
                self.event.id
            )

        self.assertEqual(
            Registration.objects.filter(
                student=self.student,
                event=self.event
            ).count(),
            0
        )

    def test_prevent_cancellation_after_event_start(self):

        registration = register_student(
            self.student,
            self.event.id
        )

        self.event.start_time = timezone.now() - timedelta(days=1)
        self.event.save()

        with self.assertRaises(ValueError):
            cancel_registration(
                registration.id,
                self.student
            )

        registration.refresh_from_db()

        self.assertEqual(
            registration.status,
            Registration.Status.CONFIRMED
        )

    def test_prevent_registration_for_cancelled_event(self):

        self.event.is_cancelled = True
        self.event.save()

        with self.assertRaises(ValueError):
            register_student(
                self.student,
                self.event.id
            )

        self.assertEqual(
            Registration.objects.filter(
                student=self.student,
                event=self.event
            ).count(),
            0
        )

    def test_reactivate_cancelled_registration(self):

        first_registration = register_student(
            self.student,
            self.event.id
        )

        cancel_registration(
            first_registration.id,
            self.student
        )

        new_registration = register_student(
            self.student,
            self.event.id
        )

        self.assertEqual(
            new_registration.status,
            Registration.Status.CONFIRMED
        )

        self.assertEqual(
            first_registration.id,
            new_registration.id
        )

        self.assertEqual(
            Registration.objects.filter(
                student=self.student,
                event=self.event
            ).count(),
            1
        )

    def test_cancel_waiting_registration_does_not_promote_another(self):

        self.event.capacity = 1
        self.event.save()

        first_registration = register_student(
            self.student,
            self.event.id
        )

        second_student = self.create_student('student2')

        second_registration = register_student(
            second_student,
            self.event.id
        )

        third_student = self.create_student('student3')

        third_registration = register_student(
            third_student,
            self.event.id
        )

        cancel_registration(
            second_registration.id,
            second_student
        )

        first_registration.refresh_from_db()
        second_registration.refresh_from_db()
        third_registration.refresh_from_db()

        self.assertEqual(
            first_registration.status,
            Registration.Status.CONFIRMED
        )

        self.assertEqual(
            second_registration.status,
            Registration.Status.CANCELLED
        )

        self.assertEqual(
            third_registration.status,
            Registration.Status.WAITING
        )

    def test_promotes_oldest_waiting_student_first(self):

        self.event.capacity = 1
        self.event.save()

        first_registration = register_student(
            self.student,
            self.event.id
        )

        second_student = self.create_student('student2')

        second_registration = register_student(
            second_student,
            self.event.id
        )

        third_student = self.create_student('student3')

        third_registration = register_student(
            third_student,
            self.event.id
        )

        cancel_registration(
            first_registration.id,
            self.student
        )

        second_registration.refresh_from_db()
        third_registration.refresh_from_db()

        self.assertEqual(
            second_registration.status,
            Registration.Status.CONFIRMED
        )

        self.assertEqual(
            third_registration.status,
            Registration.Status.WAITING
        )

        first_registration.refresh_from_db()

        self.assertEqual(
            first_registration.status,
            Registration.Status.CANCELLED
        )

    def test_confirmed_registrations_never_exceed_capacity(self):

        self.event.capacity = 1
        self.event.save()

        register_student(
            self.student,
            self.event.id
        )

        second_student = self.create_student('student2')

        register_student(
            second_student,
            self.event.id
        )

        confirmed_count = Registration.objects.filter(
            event=self.event,
            status=Registration.Status.CONFIRMED
        ).count()

        self.assertLessEqual(
            confirmed_count,
            self.event.capacity
        )

    def test_cancelled_event_hidden_from_public_but_visible_in_my_events(self):

        Registration.objects.create(
            student=self.student,
            event=self.event,
            status=Registration.Status.CONFIRMED
        )

        self.event.is_cancelled = True
        self.event.save()

        self.client.force_login(self.student)

        public_response = self.client.get('/')

        my_events_response = self.client.get(
            '/registrations/my-events/'
        )

        self.assertNotContains(
            public_response,
            self.event.title
        )

        self.assertContains(
            my_events_response,
            self.event.title
        )