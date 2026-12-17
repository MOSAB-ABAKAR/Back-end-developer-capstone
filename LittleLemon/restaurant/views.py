from django.shortcuts import render
from rest_framework import generics, viewsets

from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer


def index(request):
    """Serve the static HTML home page."""
    return render(request, 'index.html', {})


class MenuItemsView(generics.ListCreateAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
