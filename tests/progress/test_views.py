from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from rest_framework.test import APIClient

from apps.habits.models import Habit
from apps.currency.models import Currency
from apps.progress.models import ProgressRecord, ProgressFailureHistory, ProgressObjectiveCategory

class ProgressRecordViewTestCase(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email='my_email@email.com',
            first_name='my_first_name',
            last_name='my_last_name',
            password='password'
        )

        currency = Currency.objects.create(
            code='USD',
            name='US Dollar',
            symbol='$',
        )

        habit = Habit.objects.create(
            name='Test Habit A',
            user=self.user
        )

        self.progress = ProgressRecord.objects.create(
            start_date='2025-09-12T16:41:48.755Z',
            objective_days=40,
            objective_category=ProgressObjectiveCategory.MONEY,
            objective_value=1,
            currency=currency,
            habit=habit
        )

        self.api_client = APIClient()
        self.api_client.force_authenticate(user=self.user)

    def test_get_progress_record_unauthorized(self):
        response = self.client.get(reverse('progress:detail', kwargs={"pk": 1}))
        self.assertEqual(response.status_code, 401)

    def test_get_progress_record_for_habit(self):
        response = self.api_client.get(reverse('progress:detail', kwargs={"pk": 1}))
        progress = response.data["progress"]
        history = response.data["history"]

        self.assertEqual(response.status_code, 200)
        self.assertEqual(progress['habit_name'], 'Test Habit A')
        self.assertEqual(progress['objective_category'], ProgressObjectiveCategory.MONEY)
        self.assertEqual(len(history), 0)

    def tearDown(self):
        Habit.objects.all().delete()
        Currency.objects.all().delete()
        ProgressRecord.objects.all().delete()
        get_user_model().objects.all().delete()


class ProgressFailureHistoryViewTestCase(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email='my_email@email.com',
            first_name='my_first_name',
            last_name='my_last_name',
            password='password'
        )

        currency = Currency.objects.create(
            code='USD',
            name='US Dollar',
            symbol='$',
        )

        habit = Habit.objects.create(
            name='Test Habit A',
            user=self.user
        )

        self.progress = ProgressRecord.objects.create(
            start_date='2025-09-12T16:41:48.755Z',
            objective_days=40,
            objective_category=ProgressObjectiveCategory.MONEY,
            objective_value=1,
            currency=currency,
            habit=habit
        )

        self.habit_data = {
            'habit_id': habit.id
        }

        self.api_client = APIClient()
        self.api_client.force_authenticate(user=self.user)

    def test_update_progress_failure_history_unauthorized(self):
        response = self.client.post(reverse('habits:list-create'), self.habit_data)
        self.assertEqual(response.status_code, 401)

    def test_update_progress_failure_history(self):
        response = self.api_client.post(reverse('progress:update_failure'), self.habit_data)
        self.assertEqual(response.status_code, 200)

    def test_update_progress_failure_history_multiple(self):
        self.api_client.post(reverse('progress:update_failure'), self.habit_data)
        self.api_client.post(reverse('progress:update_failure'), self.habit_data)
        self.api_client.post(reverse('progress:update_failure'), self.habit_data)
        self.api_client.post(reverse('progress:update_failure'), self.habit_data)
        self.api_client.post(reverse('progress:update_failure'), self.habit_data)

        progress_failures = ProgressFailureHistory.objects.filter(progress=self.progress)

        self.assertEqual(len(progress_failures), 5)

    def tearDown(self):
        ProgressFailureHistory.objects.all().delete()
        ProgressRecord.objects.all().delete()
        Currency.objects.all().delete()
        Habit.objects.all().delete()
        get_user_model().objects.all().delete()