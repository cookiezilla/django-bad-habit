from django.db import IntegrityError, transaction
from django.test import TestCase
from django.contrib.auth import get_user_model

from apps.habits.models import Habit, HabitTemplate


class HabitModelTestCase(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email='my_email@email.com',
            first_name='my_first_name',
            last_name='my_last_name',
            password='password'
        )

    def test_create_habit_without_user(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Habit.objects.create(
                    name="habit_error",
                )

    def test_create_habit_with_user(self):
        Habit.objects.create(
            name='habit_1',
            user=self.user,
        )

        habit = Habit.objects.get(name='habit_1')
        self.assertEqual(habit.name, 'habit_1')

    def tearDown(self):
        Habit.objects.all().delete()
        get_user_model().objects.all().delete()


class HabitTemplateModelTestCase(TestCase):

    def test_create_habit_templates(self):
        HabitTemplate.objects.create(
            name='habit_1',
            description='description_1',
        )

        HabitTemplate.objects.create(
            name='habit_2',
            description='description_2',
        )

        HabitTemplate.objects.create(
            name='habit_3',
            description='description_3',
        )

        templates = HabitTemplate.objects.all()
        self.assertEqual(len(templates), 3)