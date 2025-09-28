from django.db import IntegrityError, transaction
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.contrib.auth import get_user_model

from apps.habits.models import Habit
from apps.progress.models import ProgressRecord, ProgressFailureHistory, ProgressObjectiveCategory
from apps.currency.models import Currency

class ProgressRecordTestCase(TestCase):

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

    def test_create_progress_without_habit(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                ProgressRecord.objects.create(
                    start_date='2025-09-10T16:41:48.755Z',
                    objective_days=40,
                    objective_category=ProgressObjectiveCategory.MONEY,
                    currency=self.currency_usd,
                    objective_value=1,
                )

    def test_create_progress_with_habit(self):
        habit = Habit.objects.create(
            name='Test Habit A',
            user=self.user
        )

        ProgressRecord.objects.create(
            start_date='2025-09-12T16:41:48.755Z',
            objective_days=40,
            objective_category=ProgressObjectiveCategory.MONEY,
            objective_value=1,
            currency=self.currency_usd,
            habit=habit
        )

        progress = ProgressRecord.objects.get(id=1)
        self.assertNotEqual(progress, None)
        self.assertEqual(progress.habit.name, 'Test Habit A')

    def test_create_progress_with_money_without_currency(self):
        with self.assertRaises(ValidationError):
            with transaction.atomic():
                habit = Habit.objects.create(
                    name='Test Habit A',
                    user=self.user
                )

                ProgressRecord.objects.create(
                    start_date='2025-09-12T16:41:48.755Z',
                    objective_days=40,
                    objective_category=ProgressObjectiveCategory.MONEY,
                    objective_value=1,
                    habit=habit
                )

    def test_create_progress_with_money_with_currency(self):
        habit = Habit.objects.create(
            name='Test Habit A',
            user=self.user
        )

        ProgressRecord.objects.create(
            start_date='2025-09-12T16:41:48.755Z',
            objective_days=40,
            objective_category=ProgressObjectiveCategory.MONEY,
            objective_value=1,
            currency=self.currency_usd,
            habit=habit
        )

        progress = ProgressRecord.objects.get(id=1)

        self.assertNotEqual(progress, None)
        self.assertEqual(progress.habit.name, 'Test Habit A')

    def test_create_progress_with_time_no_currency(self):
        habit = Habit.objects.create(
            name='Test Habit A',
            user=self.user
        )

        ProgressRecord.objects.create(
            start_date='2025-09-12T16:41:48.755Z',
            objective_days=40,
            objective_category=ProgressObjectiveCategory.TIME,
            objective_value=1,
            habit=habit
        )

        progress = ProgressRecord.objects.get(id=1)

        self.assertNotEqual(progress, None)
        self.assertEqual(progress.habit.name, 'Test Habit A')

    def test_create_progress_with_random_category(self):
        with self.assertRaises(ValidationError):
            with transaction.atomic():
                habit = Habit.objects.create(
                    name='Test Habit A',
                    user=self.user
                )

                ProgressRecord.objects.create(
                    start_date='2025-09-12T16:41:48.755Z',
                    objective_days=40,
                    objective_category='RANDOM_THING',
                    objective_value=1,
                    habit=habit
                )

    def tearDown(self):
        Currency.objects.all().delete()
        Habit.objects.all().delete()
        ProgressRecord.objects.all().delete()


class ProgressFailureHistoryTestCase(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email='my_email@email.com',
            first_name='my_first_name',
            last_name='my_last_name',
            password='password'
        )

    def test_create_progress_failure_without_progress(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                ProgressFailureHistory.objects.create(
                    days=30
                )

    def test_create_progress_failure_with_progress(self):
        currency = Currency.objects.create(
            code='USD',
            name='US Dollar',
            symbol='$',
        )

        habit = Habit.objects.create(
            name='Test Habit A',
            user=self.user
        )

        progress = ProgressRecord.objects.create(
            start_date='2025-09-12T16:41:48.755Z',
            objective_days=40,
            objective_category=ProgressObjectiveCategory.MONEY,
            objective_value=1,
            currency=currency,
            habit=habit
        )

        ProgressFailureHistory.objects.create(
            days=30,
            progress=progress
        )

        progress_failure = ProgressFailureHistory.objects.get(id=1)

        self.assertNotEqual(progress_failure, None)
        self.assertEqual(progress_failure.days, 30)
        self.assertEqual(progress_failure.progress.habit.name, 'Test Habit A')

    def tearDown(self):
        ProgressFailureHistory.objects.all().delete()
