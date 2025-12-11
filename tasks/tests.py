from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model
from .models import Task
import datetime

User = get_user_model()

class AuthTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_register_and_login(self):
        # register
        resp = self.client.post('/api/auth/register/', {'username':'u1','password':'pass1234','email':'u1@example.com'}, format='json')
        self.assertEqual(resp.status_code,201)
        # login
        resp = self.client.post('/api/auth/login/', {'username':'u1','password':'pass1234'}, format='json')
        self.assertEqual(resp.status_code,200)
        self.assertIn('access', resp.data)
        self.assertIn('refresh', resp.data)

class TaskTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.u1 = User.objects.create_user(username='u1', password='p')
        self.u2 = User.objects.create_user(username='u2', password='p')
        self.admin = User.objects.create_superuser(username='admin', password='p')
        # create some tasks
        Task.objects.create(title='T1', description='d', owner=self.u1, status=False, due_date=datetime.date.today())
        Task.objects.create(title='T2', description='hello world', owner=self.u2, status=True)

    def auth_client(self, user):
        resp = self.client.post('/api/auth/login/', {'username':user.username,'password':'p'}, format='json')
        token = resp.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_user_list_own_tasks(self):
        self.auth_client(self.u1)
        resp = self.client.get('/api/tasks/')
        self.assertEqual(resp.status_code,200)
        self.assertEqual(len(resp.data['results']), 1)

    def test_task_creation(self):
        self.auth_client(self.u1)
        resp = self.client.post('/api/tasks/', {'title':'New','description':'x'}, format='json')
        self.assertEqual(resp.status_code,201)
        self.assertEqual(resp.data['owner'],'u1')

    def test_rbac_user_cannot_edit_others(self):
        self.auth_client(self.u1)
        t2 = Task.objects.get(title='T2')
        resp = self.client.put(f'/api/tasks/{t2.id}/', {'title':'hack','description':'x','status':True}, format='json')
        self.assertEqual(resp.status_code,404 or 403)

    def test_search(self):
        self.auth_client(self.u2)
        resp = self.client.get('/api/tasks/?search=hello')
        self.assertEqual(resp.status_code,200)
        self.assertTrue(any('hello' in t['description'] for t in resp.data['results']))

    def test_sorting(self):
        self.auth_client(self.admin)
        resp = self.client.get('/api/tasks/?ordering=title')
        self.assertEqual(resp.status_code,200)

    def test_pagination(self):
        self.auth_client(self.u1)
        # create many
        for i in range(15):
            Task.objects.create(title=f'a{i}', owner=self.u1)
        resp = self.client.get('/api/tasks/')
        self.assertEqual(resp.status_code,200)
        self.assertIn('results', resp.data)
        self.assertLessEqual(len(resp.data['results']), 10)

    def test_status_filter(self):
        self.auth_client(self.u2)
        resp = self.client.get('/api/tasks/?status=true')
        self.assertEqual(resp.status_code,200)
        self.assertTrue(all(t['status'] == True for t in resp.data['results']))

    def test_due_date_presence(self):
        self.auth_client(self.u1)
        resp = self.client.get('/api/tasks/')
        self.assertEqual(resp.status_code,200)
