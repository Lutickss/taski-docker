from http import HTTPStatus

from django.test import Client, TestCase

from api.models import Task


class TaskAPITestCase(TestCase):
    def setUp(self):
        self.client = Client()

    def test_task_list_is_available(self):
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_task_can_be_created(self):
        response = self.client.post(
            '/api/tasks/',
            data={'title': 'Test', 'description': 'Test'},
        )
        self.assertEqual(response.status_code, HTTPStatus.CREATED)
        self.assertTrue(Task.objects.filter(title='Test').exists())
