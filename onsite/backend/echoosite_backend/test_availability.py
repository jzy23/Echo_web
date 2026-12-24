from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth import get_user_model

class AvailabilityTests(TestCase):
    def test_direct_evaluation_and_download_are_blocked(self):
        for url in ['/api/submissions/', '/api/submissions/1/run/', '/api/job-gateway/run/', '/media/challenges/test.zip', '/api/tools/download/']:
            self.assertEqual(self.client.post(url).status_code, 403, url)

    def test_upload_is_blocked(self):
        response = self.client.post('/api/challenges/', {'file': SimpleUploadedFile('test.zip', b'test')})
        self.assertEqual(response.status_code, 403)

    def test_public_pages_data(self):
        for url in ['/api/challenges/', '/api/tools/list/', '/api/tools/events/', '/api/tools/news/']:
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_login(self):
        get_user_model().objects.create_user(username='availability-test', password='test-only-password')
        response = self.client.post('/api/token/', {'username': 'availability-test', 'password': 'test-only-password'})
        self.assertEqual(response.status_code, 200)
        self.assertIn('access', response.json())
