from django.db import models, transaction, IntegrityError

class HabitManager(models.Manager):
    def create_habit(self, name, user_id, progress):
        from .models import Habit
        from apps.currency.models import Currency
        from apps.progress.models import ProgressRecord

        try:
            with transaction.atomic():

                habit = Habit.objects.create(
                    user_id=user_id,
                    name=name
                )

                payload = {
                    "start_date": progress['start_date'],
                    "objective_days": progress['days'],
                    "objective_category": progress['category'],
                    "objective_value": progress['value'],
                    "habit": habit
                }

                currency = progress.get('currency')
                if currency is not None:
                    try:
                        payload["currency"] = Currency.objects.get(code=currency)
                    except Currency.DoesNotExist:
                        raise Exception("Currency does not exist")

                ProgressRecord.objects.create(**payload)

                return habit
        except IntegrityError:
            raise Exception("It was not possible to create the habit")
