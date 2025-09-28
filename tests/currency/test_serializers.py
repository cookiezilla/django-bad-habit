from django.test import TestCase

from apps.currency.models import Currency
from apps.currency.serializers import CurrencyReadSerializer

class CurrencySerializerTestCase(TestCase):
    def setUp(self):
        self.serializer_euro_data = {
            'code': 'EUR',
            'name': 'Euro',
            'symbol': '€'
        }

        self.serializer_dollar_data = {
            'code': 'USD',
            'name': 'US Dollar',
            'symbol': '$'
        }

        self.currency = Currency.objects.create(
            code='USD',
            name='US Dollar',
            symbol='$'
        )

        Currency.objects.create(
            code='CZK',
            name='Czech Crown',
            symbol='CZK'
        )

    def test_serializer_with_object(self):
        serializer = CurrencyReadSerializer(instance=self.currency)
        data = serializer.data

        self.assertEqual(data, self.serializer_dollar_data)

    def test_serializer_with_json(self):
        serializer = CurrencyReadSerializer(data=self.serializer_euro_data)
        is_valid = serializer.is_valid()
        data = serializer.data

        self.assertTrue(is_valid)
        self.assertEqual(data, self.serializer_euro_data)

    def test_serializer_with_repeated_json(self):
        serializer = CurrencyReadSerializer(data=self.serializer_dollar_data)
        is_valid = serializer.is_valid()

        self.assertFalse(is_valid)

    def test_serializer_with_query(self):
        currencies = Currency.objects.all()
        serializer = CurrencyReadSerializer(instance=currencies, many=True)
        data = serializer.data

        self.assertEqual(len(data), 2)

    def tearDown(self):
        Currency.objects.all().delete()