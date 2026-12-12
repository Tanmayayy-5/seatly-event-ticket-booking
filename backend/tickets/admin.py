from django.contrib import admin
from .models import Event, Booking
@admin.register(Event)
class EventAdmin(admin.ModelAdmin): list_display=('code','name','category','starts_at','ticket_price','seats_available'); search_fields=('code','name','venue'); list_filter=('category',)
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin): list_display=('id','user','event','tickets','total_price','status','booked_at'); list_filter=('status',)
