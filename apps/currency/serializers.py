from rest_framework import serializers

from .models import Currency


class CurrencyReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Currency
        fields = ('name', 'code', 'symbol')