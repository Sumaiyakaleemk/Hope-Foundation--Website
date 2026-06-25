from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User


class RegistrationFlowTest(TestCase):
	def setUp(self):
		self.client = Client()

	def test_registration_creates_user(self):
		"""POST to the registration endpoint should create a new User."""
		url = reverse('register')
		data = {
			'username': 'testuser',
			'email': 'test@example.com',
			'password': 's3cretpass',
			'password2': 's3cretpass',
		}
		response = self.client.post(url, data, follow=True)
		# After successful registration we expect a redirect to home
		self.assertEqual(response.status_code, 200)
		# User should exist
		self.assertTrue(User.objects.filter(username='testuser').exists())
		user = User.objects.get(username='testuser')
		self.assertEqual(user.email, 'test@example.com')

