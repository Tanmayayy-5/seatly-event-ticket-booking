from datetime import timedelta
from decimal import Decimal
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient
from .models import Event, Booking
from .services import book_event, cancel_booking
from rest_framework.exceptions import ValidationError, PermissionDenied
User=get_user_model()

class BookingServiceTests(TestCase):
    def setUp(self):
        self.user=User.objects.create_user(username='tanmay',password='StrongPass123!')
        self.other=User.objects.create_user(username='other',password='StrongPass123!')
        self.event=Event.objects.create(code='EVT-101',name='Test Concert',venue='Indore',category='concert',starts_at=timezone.now()+timedelta(days=2),ticket_price=Decimal('499.00'),seats_available=5)
    def test_booking_reduces_seats_and_snapshots_total(self):
        booking=book_event(user=self.user,event_id=self.event.id,tickets=2)
        self.event.refresh_from_db(); self.assertEqual(self.event.seats_available,3); self.assertEqual(booking.total_price,Decimal('998.00'))
    def test_rejects_zero_tickets_without_changing_seats(self):
        with self.assertRaises(ValidationError): book_event(user=self.user,event_id=self.event.id,tickets=0)
        self.event.refresh_from_db(); self.assertEqual(self.event.seats_available,5)
    def test_rejects_overbooking_without_changing_seats(self):
        with self.assertRaises(ValidationError): book_event(user=self.user,event_id=self.event.id,tickets=6)
        self.event.refresh_from_db(); self.assertEqual(self.event.seats_available,5)
    def test_cancel_restores_seats(self):
        booking=book_event(user=self.user,event_id=self.event.id,tickets=2)
        cancel_booking(user=self.user,booking_id=booking.id)
        self.event.refresh_from_db(); booking.refresh_from_db(); self.assertEqual(self.event.seats_available,5); self.assertEqual(booking.status,'cancelled')
    def test_other_user_cannot_cancel(self):
        booking=book_event(user=self.user,event_id=self.event.id,tickets=1)
        with self.assertRaises(PermissionDenied): cancel_booking(user=self.other,booking_id=booking.id)
    def test_cannot_cancel_twice(self):
        booking=book_event(user=self.user,event_id=self.event.id,tickets=1); cancel_booking(user=self.user,booking_id=booking.id)
        with self.assertRaises(ValidationError): cancel_booking(user=self.user,booking_id=booking.id)

class ApiTests(TestCase):
    def setUp(self):
        self.client=APIClient(); self.user=User.objects.create_user(username='member',password='StrongPass123!')
    def test_register_and_login(self):
        response=self.client.post('/api/auth/register/',{'username':'newuser','email':'new@example.com','password':'StrongPass123!'},format='json')
        self.assertEqual(response.status_code,201)
        response=self.client.post('/api/auth/login/',{'username':'newuser','password':'StrongPass123!'},format='json')
        self.assertEqual(response.status_code,200); self.assertIn('access',response.data)
    def test_event_creation_requires_admin(self):
        self.client.force_authenticate(self.user)
        response=self.client.post('/api/events/',{},format='json')
        self.assertEqual(response.status_code,403)
