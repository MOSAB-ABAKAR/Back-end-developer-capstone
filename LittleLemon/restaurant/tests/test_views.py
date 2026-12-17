from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APIClient

from restaurant.models import Menu, Booking
from restaurant.serializers import MenuSerializer


class IndexViewTest(TestCase):
    def test_index_serves_html(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Little Lemon')


class MenuApiTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user('tester', password='pass12345!')
        self.client.force_authenticate(self.user)
        Menu.objects.create(title='IceCream', price=80, inventory=100)
        Menu.objects.create(title='Pasta', price=12, inventory=20)

    def test_list(self):
        response = self.client.get('/restaurant/menu/')
        self.assertEqual(response.status_code, 200)
        expected = MenuSerializer(Menu.objects.all(), many=True).data
        self.assertEqual(response.json(), expected)

    def test_create_update_delete(self):
        r = self.client.post('/restaurant/menu/',
                             {'title': 'Salad', 'price': '9.50', 'inventory': 5})
        self.assertEqual(r.status_code, 201)
        pk = r.json()['id']
        r = self.client.put(f'/restaurant/menu/{pk}',
                            {'title': 'Salad', 'price': '10.00', 'inventory': 4})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(Menu.objects.get(pk=pk).inventory, 4)
        r = self.client.delete(f'/restaurant/menu/{pk}')
        self.assertEqual(r.status_code, 204)

    def test_unauthenticated_rejected(self):
        r = APIClient().get('/restaurant/menu/')
        self.assertEqual(r.status_code, 401)


class BookingApiTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.client.force_authenticate(User.objects.create_user('tester', password='pass12345!'))

    def test_booking_crud(self):
        data = {'name': 'Ana', 'no_of_guests': 4, 'booking_date': '2026-12-20T19:00:00Z'}
        r = self.client.post('/restaurant/booking/tables/', data)
        self.assertEqual(r.status_code, 201)
        pk = r.json()['id']
        self.assertEqual(self.client.get('/restaurant/booking/tables/').status_code, 200)
        data['no_of_guests'] = 6
        r = self.client.put(f'/restaurant/booking/tables/{pk}/', data)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(Booking.objects.get(pk=pk).no_of_guests, 6)
        self.assertEqual(self.client.delete(f'/restaurant/booking/tables/{pk}/').status_code, 204)


class AuthTest(TestCase):
    def test_register_and_login(self):
        c = APIClient()
        r = c.post('/auth/users/', {'username': 'newuser', 'password': 'Str0ng!Pass99',
                                    'email': 'n@example.com'})
        self.assertEqual(r.status_code, 201)
        r = c.post('/auth/token/login/', {'username': 'newuser', 'password': 'Str0ng!Pass99'})
        self.assertEqual(r.status_code, 200)
        self.assertIn('auth_token', r.json())
