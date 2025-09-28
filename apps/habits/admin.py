from django.contrib import admin
from .models import HabitTemplate, Habit


class HabitAdmin(admin.ModelAdmin):
    list_display = ('name', 'updated_at', 'created_at')

class HabitUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'name')

admin.site.register(HabitTemplate, HabitAdmin)
admin.site.register(Habit, HabitUserAdmin)