from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import serializers
from .models import Event, Booking
User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ['id','username','email','password']
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class EventSerializer(serializers.ModelSerializer):
    is_bookable = serializers.SerializerMethodField()
    class Meta:
        model = Event
        fields = ['id','code','name','description','venue','category','starts_at','ticket_price','seats_available','is_bookable','created_at']
        read_only_fields = ['id','created_at']
    def get_is_bookable(self, obj): return obj.starts_at > timezone.now() and obj.seats_available > 0
    def validate_code(self, value): return value.strip().upper()
    def validate_ticket_price(self, value):
        if value < 0: raise serializers.ValidationError('Ticket price cannot be negative.')
        return value
    def validate_seats_available(self, value):
        if value < 0: raise serializers.ValidationError('Seats cannot be negative.')
        return value
    def validate_starts_at(self, value):
        if value <= timezone.now(): raise serializers.ValidationError('Event must be scheduled in the future.')
        return value

class BookingSerializer(serializers.ModelSerializer):
    event_name = serializers.CharField(source='event.name', read_only=True)
    event_code = serializers.CharField(source='event.code', read_only=True)
    event_starts_at = serializers.DateTimeField(source='event.starts_at', read_only=True)
    venue = serializers.CharField(source='event.venue', read_only=True)
    class Meta:
        model = Booking
        fields = ['id','event','event_name','event_code','event_starts_at','venue','tickets','total_price','booked_at','status']
        read_only_fields = fields
