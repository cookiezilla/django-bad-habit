from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from ..currency.models import Currency
from ..habits.models import Habit

from .managers import ProgressRecordManager, ProgressFailureHistoryManager

class ProgressObjectiveCategory(models.TextChoices):
    MONEY = 'MONEY', 'Money'
    TIME = 'TIME', 'Time'


class ProgressRecord(models.Model):
    start_date = models.DateTimeField()

    objective_days = models.PositiveSmallIntegerField()
    objective_category = models.TextField(choices=ProgressObjectiveCategory.choices, null=False)
    objective_value = models.PositiveIntegerField()
    currency = models.ForeignKey(Currency, on_delete=models.DO_NOTHING, null=True, blank=True, related_name='progress')
    last_failure_date = models.DateTimeField(blank=True, null=True)

    notification_enabled = models.BooleanField(default=False)
    notification_solo = models.BooleanField(default=False)
    notification_time = models.TimeField(null=True, blank=True)

    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name='progress')

    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = ProgressRecordManager()

    def save(self, *args, **kwargs):
        if not self.objective_category == ProgressObjectiveCategory.MONEY and not self.objective_category == ProgressObjectiveCategory.TIME:
            raise ValidationError({
                "objective_category": "Objective category has to be MONEY or TIME"
            })

        if self.objective_category == ProgressObjectiveCategory.MONEY.value and not self.currency:
            raise ValidationError({
                "currency": "Currency is required when category is MONEY"
            })
        super().save(*args, **kwargs)

    def update_last_failure_date(self):
        now = timezone.now()
        self.last_failure_date = now
        self.save()

    def __str__(self):
        return str(self.id)


class ProgressFailureHistory(models.Model):
    failure_date = models.DateTimeField(auto_now_add=True)
    days = models.PositiveSmallIntegerField()
    progress = models.ForeignKey(ProgressRecord, on_delete=models.DO_NOTHING, related_name='failure_history')
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = ProgressFailureHistoryManager()

    class Meta:
        verbose_name_plural = 'Progress failure history'

    def __str__(self):
        return str(self.id)