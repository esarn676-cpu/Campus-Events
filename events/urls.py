from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_list, name='event_list'),

    path(
        'event/<int:event_id>/',
        views.event_detail,
        name='event_detail'
    ),

    path(
        'organizer/events/create/',
        views.create_event_view,
        name='create_event'
    ),

    path(
        'organizer/events/',
        views.organizer_events_view,
        name='organizer_events'
    ),

    path(
        'organizer/events/<int:event_id>/edit/',
        views.edit_event_view,
        name='edit_event'
    ),

    path(
        'organizer/events/<int:event_id>/cancel/',
        views.cancel_event_view,
        name='cancel_event'
    ),

    path(
        'organizer/events/<int:event_id>/participants/',
        views.event_participants_view,
        name='event_participants'
    ),
]