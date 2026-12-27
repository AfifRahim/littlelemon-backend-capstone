from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from restaurant.models import Booking, Menu
from restaurant.serializers import MenuSerializer


class MenuViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='test-pass-123')
        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        Menu.objects.create(title="Greek Salad", price=12.50, inventory=10)
        Menu.objects.create(title="Bruschetta", price=5.99, inventory=20)

    def test_getall(self):
        response = self.client.get('/restaurant/menu/')
        expected = MenuSerializer(Menu.objects.all(), many=True).data
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, expected)

    def test_requires_authentication(self):
        response = APIClient().get('/restaurant/menu/')
        self.assertEqual(response.status_code, 401)

    def test_create_update_delete_menu_item(self):
        response = self.client.post('/restaurant/menu/', {'title': 'Lemon Dessert', 'price': '5.00', 'inventory': 15})
        self.assertEqual(response.status_code, 201)
        pk = response.data['id']
        response = self.client.put(f'/restaurant/menu/{pk}', {'title': 'Lemon Dessert', 'price': '6.00', 'inventory': 12})
        self.assertEqual(response.data['price'], '6.00')
        response = self.client.delete(f'/restaurant/menu/{pk}')
        self.assertEqual(response.status_code, 204)


class BookingViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='booker', password='test-pass-123')
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_create_and_list_booking(self):
        response = self.client.post('/restaurant/booking/tables/',
                                    {'name': 'Maria', 'no_of_guests': 4, 'booking_date': '2027-01-10T19:00:00Z'})
        self.assertEqual(response.status_code, 201)
        response = self.client.get('/restaurant/booking/tables/')
        self.assertEqual(len(response.data), 1)
        self.assertEqual(Booking.objects.first().name, 'Maria')

    def test_rejects_invalid_guest_count(self):
        response = self.client.post('/restaurant/booking/tables/',
                                    {'name': 'Tom', 'no_of_guests': 0, 'booking_date': '2027-01-10T19:00:00Z'})
        self.assertEqual(response.status_code, 400)
