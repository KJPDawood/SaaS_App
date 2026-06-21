from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from .models import Item

User = get_user_model()

class ItemModelTest(TestCase):
    def setUp(self):
        self.vendor = User.objects.create_user(username='vendor', password='pass', role='vendor')

    def test_create_item(self):
        item = Item.objects.create(name='Test Item', unit='kg', price=10.0, stock=100, vendor=self.vendor)
        self.assertEqual(item.name, 'Test Item')
        self.assertEqual(item.stock, 100)

class ItemAPITest(APITestCase):
    def setUp(self):
        self.vendor = User.objects.create_user(username='vendor', password='pass', role='vendor')
        self.client.force_authenticate(user=self.vendor)

    def test_create_item(self):
        data = {'name': 'New Item', 'unit': 'pcs', 'price': 5.0, 'stock': 50}
        response = self.client.post('/api/items/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Item.objects.count(), 1)

    def test_list_items(self):
        Item.objects.create(name='Item1', unit='kg', price=10.0, stock=100, vendor=self.vendor)
        response = self.client.get('/api/items/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
