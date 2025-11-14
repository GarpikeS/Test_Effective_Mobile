from django.test import TestCase
from rest_framework.test import APIClient
from django.urls import reverse
from .models import Role, User, BusinessElement, AccessRoleRule

class AuthSystemTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.role = Role.objects.create(name='user')
        self.user = User.objects.create_user(email='test@example.com', password='pass1234', name='Test User')
        self.user.roles.add(self.role)
        self.elem = BusinessElement.objects.create(name='products')
        AccessRoleRule.objects.create(role=self.role, business_element=self.elem, can_read=True)

    def test_register(self):
        response = self.client.post(reverse('register'), {
            'email': 'new@example.com',
            'password': 'pass1234',
            'password_confirm': 'pass1234',
            'name': 'New User'
        })
        self.assertEqual(response.status_code, 201)

    def test_login(self):
        response = self.client.post(reverse('login'), {
            'email': 'test@example.com',
            'password': 'pass1234'
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn('token', response.data)

    def test_mock_product_access(self):
        # Авторизуем пользователя через JWT
        login_resp = self.client.post(reverse('login'), {
            'email': 'test@example.com',
            'password': 'pass1234'
        })
        token = login_resp.data['token']
        # Передаем токен как Bearer
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + token)
        resp = self.client.get(reverse('products'))
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(isinstance(resp.data, list))

    def test_forbidden_without_perm(self):
        # Удаляем правило доступа
        AccessRoleRule.objects.all().delete()
        login_resp = self.client.post(reverse('login'), {'email': 'test@example.com', 'password': 'pass1234'})
        token = login_resp.data['token']
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + token)
        resp = self.client.get(reverse('products'))
        self.assertEqual(resp.status_code, 403)

    def test_unauthorized(self):
        resp = self.client.get(reverse('products'))
        self.assertEqual(resp.status_code, 401)
