from sys import exception

from django.utils import timezone

from rest_framework import serializers

from apps.currency.serializers import CurrencyReadSerializer
from apps.progress.models import ProgressFailureHistory, ProgressRecord


class ProgressReadSerializer(serializers.Serializer):
    start_date = serializers.DateTimeField(required=True)
    days = serializers.IntegerField(min_value=1)
    category = serializers.CharField(required=True)
    value = serializers.IntegerField(min_value=1)
    currency = serializers.CharField(required=False)


class ProgressFailureCreateSerializer(serializers.Serializer):
    habit_id = serializers.IntegerField(min_value=1, required=True)

    def validate_habit_id(self, value):
        try:
            progress = ProgressRecord.objects.get(habit=value)
            self.context['progress'] = progress
            return value
        except ProgressRecord.DoesNotExist:
            raise serializers.ValidationError("There is no progress record for this habit id.")

    def create(self, validated_data):
        progress: ProgressRecord = self.context['progress']
        user_id = self.context['user_id']

        if progress.habit.user.id == user_id:
            try:
                progress_failure = ProgressFailureHistory.objects.add_failure_to_history(
                    progress=progress
                )
                return progress_failure
            except Exception as e:
                raise e
        else:
            raise Exception("Invalid habit id")


class ProgressDetailSerializer(serializers.Serializer):

    #Nested Serializer classes

    class DetailSerializer(serializers.ModelSerializer):
        habit_name = serializers.CharField(source="habit.name")
        currency = CurrencyReadSerializer(read_only=True)

        class Meta:
            model = ProgressRecord
            fields = ('start_date',
                      'habit_name',
                      'objective_days',
                      'objective_category',
                      'objective_value',
                      'currency',
                      'last_failure_date',
                      'notification_enabled')

    class HistorySerializer(serializers.ModelSerializer):
        class Meta:
            model = ProgressFailureHistory
            fields = ('failure_date', 'days')

    #Serializer fields

    progress = DetailSerializer()
    history = HistorySerializer(many=True)