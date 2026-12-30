from django.urls import path
from . import views

urlpatterns = [
    path(
        'event/<int:event_id>/register/',
        views.register_view,
        name='register'
    ),

    path(
        'registration/<int:registration_id>/cancel/',
        views.cancel_view,
        name='cancel_registration'
    ),

    path(
        'my-events/',
        views.my_events_view,
        name='my_events'
    ),
]