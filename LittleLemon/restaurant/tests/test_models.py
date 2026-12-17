from django.test import TestCase
from restaurant.models import Menu, Booking


class MenuModelTest(TestCase):
    def test_get_item(self):
        item = Menu.objects.create(title='IceCream', price=80, inventory=100)
        self.assertEqual(str(item), 'IceCream : 80')


class BookingModelTest(TestCase):
    def test_str(self):
        b = Booking.objects.create(name='Ana', no_of_guests=4,
                                   booking_date='2026-12-20T19:00:00Z')
        self.assertEqual(str(b), 'Ana (4 guests)')
