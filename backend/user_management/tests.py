from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.test import TestCase
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from rest_framework.test import APITestCase
from rest_framework import status
from .models import User

User = get_user_model()

class UserModelTest(TestCase):
    def test_create_user(self):
        user = User.objects.create_user(username='testuser', password='testpass', role='client')
        self.assertEqual(user.username, 'testuser')
        self.assertEqual(user.role, 'client')
        self.assertTrue(user.check_password('testpass'))

class UserAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass', role='client')

    def test_register_user(self):
        data = {'username': 'newuser', 'password': 'newpass', 'email': 'newuser@example.com', 'role': 'client'}
        response = self.client.post('/api/register/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 2)
        created_user = User.objects.get(username='newuser')
        self.assertFalse(created_user.is_active)
        self.assertFalse(created_user.email_verified)

    def test_password_reset_request(self):
        self.user.email = 'testuser@example.com'
        self.user.save(update_fields=['email'])
        response = self.client.post('/api/auth/password-reset/', {'email': 'testuser@example.com'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_verify_email(self):
        user = User.objects.create_user(username='verifyuser', email='verify@example.com', password='verify123', role='client')
        user.is_active = False
        user.email_verified = False
        user.save(update_fields=['is_active', 'email_verified'])
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)
        response = self.client.get(f'/api/auth/email-verify/{uid}/{token}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        user.refresh_from_db()
        self.assertTrue(user.is_active)
        self.assertTrue(user.email_verified)

    def test_user_list_authenticated(self):
        admin = User.objects.create_superuser(username='admin', password='adminpass', email='admin@example.com')
        admin.role = 'admin'
        admin.is_staff = True
        admin.save(update_fields=['role', 'is_staff'])
        self.client.force_authenticate(user=admin)
        response = self.client.get('/api/users/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_user_list_client_forbidden(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/users/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_user_profile_endpoint(self):
        self.user.email = 'profile@example.com'
        self.user.save(update_fields=['email'])
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/user-management/profile/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], self.user.username)
        self.assertEqual(response.data['email'], self.user.email)

    def test_change_password(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/user-management/change-password/', {
            'old_password': 'testpass',
            'new_password': 'newstrongpass123'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password('newstrongpass123'))

    def test_user_list_unauthenticated(self):
        response = self.client.get('/api/users/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
