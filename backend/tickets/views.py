from django.contrib.auth import get_user_model
from django.db.models import Q
from django.utils.dateparse import parse_datetime, parse_date
from rest_framework import generics, status, viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from .models import Event, Booking
from .serializers import RegisterSerializer, EventSerializer, BookingSerializer
from .permissions import IsAdminOrReadOnly
from .services import book_event, cancel_booking
User=get_user_model()

class HealthView(APIView):
    permission_classes=[AllowAny]
    authentication_classes=[]
    def get(self, request): return Response({'status':'ok','service':'event-ticket-api'})

class RegisterView(generics.CreateAPIView):
    serializer_class=RegisterSerializer
    permission_classes=[AllowAny]
    authentication_classes=[]

class EventViewSet(viewsets.ModelViewSet):
    serializer_class=EventSerializer
    permission_classes=[IsAdminOrReadOnly]
    def get_queryset(self):
        qs=Event.objects.all()
        if self.action == 'list' or self.action == 'search': qs=qs.filter(starts_at__gt=__import__('django.utils.timezone',fromlist=['now']).now())
        return qs
    @action(detail=False, methods=['get'], permission_classes=[AllowAny], authentication_classes=[])
    def search(self, request):
        qs=Event.objects.filter(starts_at__gt=__import__('django.utils.timezone',fromlist=['now']).now())
        q=request.query_params.get('q','').strip()
        if q: qs=qs.filter(Q(name__icontains=q)|Q(venue__icontains=q)|Q(code__icontains=q))
        category=request.query_params.get('category')
        if category: qs=qs.filter(category=category.lower())
        for key,field in [('date_from','starts_at__date__gte'),('date_to','starts_at__date__lte')]:
            value=request.query_params.get(key)
            if value:
                if not parse_date(value): raise ValidationError({key:'Use YYYY-MM-DD.'})
                qs=qs.filter(**{field:value})
        for key,lookup in [('min_price','ticket_price__gte'),('max_price','ticket_price__lte')]:
            value=request.query_params.get(key)
            if value:
                try: amount=float(value)
                except ValueError: raise ValidationError({key:'Enter a valid number.'})
                if amount<0: raise ValidationError({key:'Price cannot be negative.'})
                qs=qs.filter(**{lookup:amount})
        return Response(EventSerializer(qs, many=True).data)
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated], url_path='book')
    def book(self, request, pk=None):
        booking=book_event(user=request.user,event_id=pk,tickets=request.data.get('tickets'))
        return Response(BookingSerializer(booking).data,status=status.HTTP_201_CREATED)
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated], url_path='add-seats')
    def add_seats(self, request, pk=None):
        if not request.user.is_staff: return Response({'detail':'Admin access required.'},status=403)
        try: seats=int(request.data.get('seats'))
        except (TypeError,ValueError): raise ValidationError({'seats':'Enter a whole number.'})
        if seats<1: raise ValidationError({'seats':'Add at least one seat.'})
        event=self.get_object(); event.seats_available += seats; event.save(update_fields=['seats_available','updated_at'])
        return Response(EventSerializer(event).data)

class MyBookingsView(generics.ListAPIView):
    serializer_class=BookingSerializer
    permission_classes=[IsAuthenticated]
    def get_queryset(self): return Booking.objects.filter(user=self.request.user).select_related('event')

class CancelBookingView(APIView):
    permission_classes=[IsAuthenticated]
    def post(self, request, pk):
        booking=cancel_booking(user=request.user,booking_id=pk)
        return Response(BookingSerializer(booking).data)
