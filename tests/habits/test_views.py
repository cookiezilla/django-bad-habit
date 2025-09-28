from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from rest_framework.test import APIClient

from apps.habits.models import HabitTemplate, Habit
from apps.currency.models import Currency
from apps.progress.models import ProgressRecord

class HabitTemplateViewTestCase(TestCase):
    def setUp(self):
        HabitTemplate.objects.create(
            name='Test Habit',
            description='Test description',
        )

        HabitTemplate.objects.create(
            name='Test Habit 2',
            description='Test description 2',
        )

        HabitTemplate.objects.create(
            name='Test Habit 3',
            description='Test description 3',
        )

        HabitTemplate.objects.create(
            name='Test Habit 4',
            description='Test description 4',
        )

    def test_get_templates(self):
        response = self.client.get(reverse('habits:list-templates'))
        data = response.data

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(data), 4)

    def test_add_template(self):
        HabitTemplate.objects.create(
            name='Test Habit 5',
            description='Test description 5',
        )

        response = self.client.get(reverse('habits:list-templates'))
        data = response.data

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(data), 5)


class HabitViewTestCase(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email='my_email@email.com',
            first_name='my_first_name',
            last_name='my_last_name',
            password='password'
        )

        self.currency_usd = Currency.objects.create(
            code='USD',
            name='US Dollar',
            symbol='$',
        )

        self.habit_data = {
            'habit_name': 'Test Habit',
            'progress': {
                'start_date': '2025-09-09T16:41:48.755Z',
                "days": 30,
                "category": "MONEY",
                "value": 1,
                "currency": "USD"
            }
        }

        self.api_client = APIClient()
        self.api_client.force_authenticate(user=self.user)

    def test_create_habit_unauthorized(self):
        response = self.client.post(reverse('habits:list-create'), self.habit_data)
        self.assertEqual(response.status_code, 401)

    def test_get_habit_unauthorized(self):
        response = self.client.post(reverse('habits:list-create'), self.habit_data)
        self.assertEqual(response.status_code, 401)

    def test_create_habit(self):
        response = self.api_client.post(reverse('habits:list-create'), self.habit_data, format='json')
        self.assertEqual(response.status_code, 201)

    def test_get_habit(self):
        response = self.api_client.get(reverse('habits:list-create'))
        self.assertEqual(response.status_code, 200)

    def test_get_habit_after_create(self):
        habit = Habit.objects.create(
            name='Test Habit A',
            user=self.user
        )

        ProgressRecord.objects.create(
            start_date='2025-09-12T16:41:48.755Z',
            objective_days=40,
            objective_category='MONEY',
            objective_value=1,
            currency=self.currency_usd,
            habit=habit
        )

        habit_2 = Habit.objects.create(
            name='Test Habit B',
            user=self.user
        )

        ProgressRecord.objects.create(
            start_date='2025-09-10T16:41:48.755Z',
            objective_days=40,
            objective_category='TIME',
            objective_value=1,
            habit=habit_2
        )

        response = self.api_client.get(reverse('habits:list-create'))
        habits = response.data.get('habits')

        first_habit_name = habits[0].get('habit_name')
        second_habit_name = habits[1].get('habit_name')

        first_habit_currency = habits[0].get('currency')
        second_habit_currency = habits[1].get('currency')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(habits), 2)
        self.assertEqual(first_habit_name, 'Test Habit B')
        self.assertEqual(second_habit_name, 'Test Habit A')
        self.assertEqual(first_habit_currency, None)
        self.assertNotEqual(second_habit_currency, None)

    def tearDown(self):
        Habit.objects.all().delete()
        Currency.objects.all().delete()
        get_user_model().objects.all().delete()