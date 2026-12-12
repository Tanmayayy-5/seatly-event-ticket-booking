from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EventViewSet, MyBookingsView, CancelBookingView
router=DefaultRouter()
router.register('events',EventViewSet,basename='event')
urlpatterns=[path('',include(router.urls)),path('bookings/me/',MyBookingsView.as_view()),path('bookings/<int:pk>/cancel/',CancelBookingView.as_view())]
