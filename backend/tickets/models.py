from django.conf import settings
from django.db import models
from django.utils import timezone

class Event(models.Model):
    CATEGORY_CHOICES = [(x,x.title()) for x in ['concert','conference','sports','theatre','workshop','other']]
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=160)
    description = models.TextField(blank=True)
    venue = models.CharField(max_length=180)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    starts_at = models.DateTimeField()
    ticket_price = models.DecimalField(max_digits=10, decimal_places=2)
    seats_available = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ['starts_at']
        indexes = [models.Index(fields=['starts_at','category']), models.Index(fields=['name','venue'])]
    def __str__(self): return f'{self.code} - {self.name}'
    @property
    def has_started(self): return self.starts_at <= timezone.now()

class Booking(models.Model):
    STATUS_CHOICES = [('confirmed','Confirmed'),('cancelled','Cancelled')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='bookings')
    event = models.ForeignKey(Event, on_delete=models.PROTECT, related_name='bookings')
    tickets = models.PositiveIntegerField()
    total_price = models.DecimalField(max_digits=12, decimal_places=2)
    booked_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='confirmed')
    class Meta:
        ordering = ['-booked_at']
        indexes = [models.Index(fields=['user','status']), models.Index(fields=['event','status'])]
    def __str__(self): return f'Booking #{self.pk} ({self.status})'
