from django.db import transaction, IntegrityError
from rest_framework import serializers
from django.db.models import Sum, F

from .models import HabitTemplate, Habit
from ..progress.serializers import ProgressReadSerializer
from ..currency.serializers import CurrencyReadSerializer
from ..progress.models import ProgressRecord, ProgressObjectiveCategory
from ..currency.models import Currency

class HabitTemplateReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = HabitTemplate
        fields = ('id', 'name', 'description', 'icon')


class HabitCreateSerializer(serializers.Serializer):
    habit_name = serializers.CharField(required=True, max_length=100)
    progress = ProgressReadSerializer()

    def validate(self, attrs):
        progress_attrs = attrs.get('progress')
        category = progress_attrs.get('category')
        currency = progress_attrs.get('currency')

        if category == ProgressObjectiveCategory.MONEY.value and currency is None:
            raise serializers.ValidationError({"currency": "Currency is required for money objectives."})

        if category == ProgressObjectiveCategory.TIME.value and currency is not None:
            raise serializers.ValidationError({"currency": "Currency is not required for time objectives."})

        return attrs

    def create(self, validated_data):
        user_id = self.context['user_id']
        name = validated_data['habit_name']
        progress = validated_data.pop('progress')

        try:
            return Habit.objects.create_habit(name, user_id, progress)
        except Exception as e:
            raise e

#optimize this query
class HabitReadSerializer(serializers.Serializer):


    class ContentSerializer(serializers.ModelSerializer):
        progress_id = serializers.IntegerField(source="id")
        habit_name = serializers.CharField(source="habit.name")
        currency = CurrencyReadSerializer(read_only=True)

        class Meta:
            model = ProgressRecord
            fields = [
                "habit_id",
                "habit_name",
                "progress_id",
                "start_date",
                "objective_days",
                "objective_category",
                "objective_value",
                "last_failure_date",
                "currency"
            ]

    time_saving = serializers.SerializerMethodField()
    money_saving = serializers.SerializerMethodField()
    habits = serializers.SerializerMethodField()

    def get_time_saving(self, obj):
        time = 0
        for item in obj:
            if item.objective_category == 'TIME':
                time += item.objective_value

        return time

    def get_money_saving(self, obj):
        qs = obj.filter(objective_category="MONEY").values(
            code=F("currency__code"),
            name=F("currency__name"),
            symbol=F("currency__symbol"),
        ).annotate(value=Sum("objective_value"))

        return {
            row["code"]: {
                "name": row["name"],
                "value": row["value"],
                "symbol": row["symbol"],
            }
            for row in qs
        }

    def get_habits(self, obj):
        return HabitReadSerializer.ContentSerializer(obj, many=True).data