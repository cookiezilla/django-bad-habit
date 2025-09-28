from django.db import models
from ..profiles.models import UserAccount
from .managers import HabitManager

class HabitTemplate(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.FileField(upload_to='habits/icons', blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Habit(models.Model):
    user = models.ForeignKey(UserAccount, blank=False, null=False, on_delete=models.DO_NOTHING)
    name = models.CharField(max_length=100, null=False)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = HabitManager()

    def __str__(self):
        return self.name