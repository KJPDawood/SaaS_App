from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from item_management.models import Item
from .models import Sale, SaleItem

User = get_user_model()

class SaleModelTest(TestCase):
    def setUp(self):
        self.vendor = User.objects.create_user(username='vendor', password='pass', role='vendor')
        self.client_user = User.objects.create_user(username='client', password='pass', role='client')
        self.item = Item.objects.create(name='Item', unit='kg', price=10.0, stock=100, vendor=self.vendor)

    def test_create_sale(self):
        sale = Sale.objects.create(client=self.client_user, vendor=self.vendor, total=50.0)
        self.assertEqual(sale.total, 50.0)

    def test_sale_item_stock_update(self):
        sale = Sale.objects.create(client=self.client_user, vendor=self.vendor, total=20.0)
        sale_item = SaleItem.objects.create(sale=sale, item=self.item, quantity=2, price=10.0)
        self.item.refresh_from_db()
        self.assertEqual(self.item.stock, 98)

class SaleAPITest(APITestCase):
    def setUp(self):
        self.vendor = User.objects.create_user(username='vendor', password='pass', role='vendor')
        self.client_user = User.objects.create_user(username='client', password='pass', role='client')
        self.item = Item.objects.create(name='Item', unit='kg', price=10.0, stock=100, vendor=self.vendor)
        self.client.force_authenticate(user=self.client_user)

    def test_create_sale(self):
        data = {'bill_number': 'B001', 'vendor': self.vendor.id, 'total': 20.0, 'items': [{'item': self.item.id, 'quantity': 2, 'price': 10.0}]}
        response = self.client.post('/api/sales/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Sale.objects.count(), 1)
        self.item.refresh_from_db()
        self.assertEqual(self.item.stock, 98)

    def test_sale_response_includes_client_and_vendor_name(self):
        data = {'bill_number': 'B002', 'vendor': self.vendor.id, 'total': 20.0, 'items': [{'item': self.item.id, 'quantity': 2, 'price': 10.0}]}
        response = self.client.post('/api/sales/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data.get('client_name'), self.client_user.username)
        self.assertEqual(response.data.get('vendor_name'), self.vendor.username)
