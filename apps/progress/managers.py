from django.utils import timezone
from django.db import models, transaction, IntegrityError

class ProgressRecordManager(models.Manager):
    def with_habits_from_user(self, user_id):
        return (self.get_queryset()
                .filter(habit__user_id=user_id)
                .select_related("habit", "currency")
                .order_by("start_date"))  # joins HabitUser and Currency.order_by("start_date")


class ProgressFailureHistoryManager(models.Manager):
    def add_failure_to_history(self, progress):
        from .models import ProgressRecord, ProgressFailureHistory

        try:
            with transaction.atomic():
                now = timezone.now()

                progress_record: ProgressRecord = progress

                if not progress_record.last_failure_date:
                    then = progress_record.start_date
                else:
                    then = progress_record.last_failure_date

                time_delta = now - then

                progress_record.update_last_failure_date()

                progress_failure = ProgressFailureHistory.objects.create(
                    days=time_delta.days,
                    progress=progress_record
                )

                return progress_failure
        except IntegrityError:
            raise Exception("It was not possible to create a failure row at the history")