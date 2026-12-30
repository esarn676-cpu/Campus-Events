from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from django.contrib.auth import get_user_model

from .models import Event
from .services import update_event
from registrations.models import Registration


User = get_user_model()


class OrganizerEventTests(TestCase):

    def setUp(self):

        self.organizer = User.objects.create_user(
            username='organizer1',
            password='test12345',
            role='ORGANIZER'
        )

        self.other_organizer = User.objects.create_user(
            username='organizer2',
            password='test12345',
            role='ORGANIZER'
        )

        self.student = User.objects.create_user(
            username='student1',
            password='test12345',
            role='STUDENT'
        )

        self.event = Event.objects.create(
            title='Test Event',
            description='Test Description',
            category='Education',
            location='University',
            start_time=timezone.now() + timedelta(days=10),
            capacity=20,
            organizer=self.organizer
        )

    def test_organizer_can_view_own_events(self):

        self.client.force_login(self.organizer)

        response = self.client.get(
            reverse('organizer_events')
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Event')

    def test_student_cannot_view_organizer_events(self):

        self.client.force_login(self.student)

        response = self.client.get(
            reverse('organizer_events')
        )

        self.assertEqual(response.status_code, 403)

    def test_organizer_cannot_edit_other_organizers_event(self):

        self.client.force_login(self.other_organizer)

        response = self.client.get(
            reverse('edit_event', args=[self.event.id])
        )

        self.assertEqual(response.status_code, 404)

    def test_organizer_cannot_cancel_other_organizers_event(self):

        self.client.force_login(self.other_organizer)

        response = self.client.post(
            reverse('cancel_event', args=[self.event.id])
        )

        self.assertEqual(response.status_code, 404)

        self.event.refresh_from_db()
        self.assertFalse(self.event.is_cancelled)

    def test_organizer_can_cancel_own_event(self):

        self.client.force_login(self.organizer)

        response = self.client.post(
            reverse('cancel_event', args=[self.event.id])
        )

        self.assertEqual(response.status_code, 302)

        self.event.refresh_from_db()
        self.assertTrue(self.event.is_cancelled)

    def test_organizer_can_view_own_event_participants(self):

        Registration.objects.create(
            student=self.student,
            event=self.event,
            status=Registration.Status.CONFIRMED
        )

        self.client.force_login(self.organizer)

        response = self.client.get(
            reverse('event_participants', args=[self.event.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'student1')

    def test_organizer_cannot_view_other_event_participants(self):

        self.client.force_login(self.other_organizer)

        response = self.client.get(
            reverse('event_participants', args=[self.event.id])
        )

        self.assertEqual(response.status_code, 404)

    def test_organizer_cannot_reduce_capacity_below_confirmed_registrations(self):

        Registration.objects.create(
            student=self.student,
            event=self.event,
            status=Registration.Status.CONFIRMED
        )

        event_data = {
            'title': self.event.title,
            'description': self.event.description,
            'category': self.event.category,
            'location': self.event.location,
            'start_time': self.event.start_time,
            'capacity': 0,
        }

        with self.assertRaises(ValueError):
            update_event(
                self.organizer,
                self.event.id,
                event_data
            )


class EventSearchTests(TestCase):

    def setUp(self):

        self.organizer = User.objects.create_user(
            username='organizer',
            password='test12345',
            role='ORGANIZER'
        )

        self.python_event = Event.objects.create(
            title='Python Workshop',
            description='Learn Python programming',
            category='Programming',
            location='University',
            start_time=timezone.now() + timedelta(days=5),
            capacity=30,
            organizer=self.organizer
        )

        self.ai_event = Event.objects.create(
            title='AI Workshop',
            description='Artificial Intelligence',
            category='Technology',
            location='Library',
            start_time=timezone.now() + timedelta(days=7),
            capacity=25,
            organizer=self.organizer
        )

    def test_search_events_by_title(self):

        response = self.client.get(
            reverse('event_list'),
            {'search': 'Python'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Python Workshop')
        self.assertNotContains(response, 'AI Workshop')

    def test_filter_events_by_category(self):

        response = self.client.get(
            reverse('event_list'),
            {'category': 'Technology'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'AI Workshop')
        self.assertNotContains(response, 'Python Workshop')