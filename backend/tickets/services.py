from decimal import Decimal
from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError, PermissionDenied
from .models import Event, Booking

@transaction.atomic
def book_event(*, user, event_id, tickets):
    if isinstance(tickets, bool) or not isinstance(tickets, int) or tickets < 1:
        raise ValidationError({'tickets':'Enter a whole number of at least 1.'})
    event = Event.objects.select_for_update().filter(pk=event_id).first()
    if event is None: raise ValidationError({'event':'Event not found.'})
    if event.starts_at <= timezone.now(): raise ValidationError({'event':'This event has already started.'})
    if tickets > event.seats_available: raise ValidationError({'tickets':f'Only {event.seats_available} seat(s) remain.'})
    event.seats_available -= tickets
    event.save(update_fields=['seats_available','updated_at'])
    return Booking.objects.create(user=user,event=event,tickets=tickets,total_price=event.ticket_price * Decimal(tickets))

@transaction.atomic
def cancel_booking(*, user, booking_id):
    booking = Booking.objects.select_for_update().select_related('event').filter(pk=booking_id).first()
    if booking is None: raise ValidationError({'booking':'Booking not found.'})
    if booking.user_id != user.id: raise PermissionDenied('You can cancel only your own bookings.')
    if booking.status == 'cancelled': raise ValidationError({'booking':'This booking is already cancelled.'})
    event = Event.objects.select_for_update().get(pk=booking.event_id)
    if event.starts_at <= timezone.now(): raise ValidationError({'booking':'Bookings cannot be cancelled after the event starts.'})
    booking.status = 'cancelled'
    booking.save(update_fields=['status'])
    event.seats_available += booking.tickets
    event.save(update_fields=['seats_available','updated_at'])
    return booking
