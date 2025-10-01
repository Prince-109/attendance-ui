from django.test import TestCase, Client
from django.contrib.auth.models import User, Group
from django.urls import reverse
import json

class LoginViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        # Create groups
        self.admin_group = Group.objects.create(name='admin')
        self.guard_group = Group.objects.create(name='guard')
        # Create users
        self.admin_user = User.objects.create_user(username='admin_user', password='password123')
        self.admin_user.groups.add(self.admin_group)
        self.guard_user = User.objects.create_user(username='guard_user', password='password123')
        self.guard_user.groups.add(self.guard_group)
        self.regular_user = User.objects.create_user(username='regular_user', password='password123')

    def test_login_admin_success(self):
        response = self.client.post(reverse('login'), json.dumps({'username': 'admin_user', 'password': 'password123'}), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('message', data)
        self.assertEqual(data['message'], 'Login successful')

    def test_login_guard_success(self):
        response = self.client.post(reverse('login'), json.dumps({'username': 'guard_user', 'password': 'password123'}), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('message', data)
        self.assertEqual(data['message'], 'Login successful')

    def test_login_regular_user_unauthorized(self):
        response = self.client.post(reverse('login'), json.dumps({'username': 'regular_user', 'password': 'password123'}), content_type='application/json')
        self.assertEqual(response.status_code, 403)
        data = response.json()
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Unauthorized role')

    def test_login_invalid_credentials(self):
        response = self.client.post(reverse('login'), json.dumps({'username': 'admin_user', 'password': 'wrongpassword'}), content_type='application/json')
        self.assertEqual(response.status_code, 401)
        data = response.json()
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Invalid credentials')

    def test_login_invalid_json(self):
        response = self.client.post(reverse('login'), 'invalid json', content_type='application/json')
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Invalid JSON or missing fields')

    def test_login_missing_fields(self):
        response = self.client.post(reverse('login'), json.dumps({'username': 'admin_user'}), content_type='application/json')
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Invalid JSON or missing fields')

    def test_login_get_method(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 405)
        data = response.json()
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'POST method required')
