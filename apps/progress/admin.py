from django.contrib import admin
from .models import ProgressRecord, ProgressFailureHistory


class ProgressRecordAdmin(admin.ModelAdmin):
    list_display = ('habit_user_id_display', 'habit', 'start_date', 'objective_category', 'objective_days')

    def habit_user_id_display(self, obj):
        return obj.habit.id

    habit_user_id_display.short_description = 'Habit User Id'


class ProgressHistoryAdmin(admin.ModelAdmin):
    list_display = ('progress', 'failure_date')


admin.site.register(ProgressRecord, ProgressRecordAdmin)
admin.site.register(ProgressFailureHistory, ProgressHistoryAdmin)