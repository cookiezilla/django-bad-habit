from django.db import IntegrityError, transaction
from django.test import TestCase
from apps.currency.models import Currency

class CurrencyModelTestCase(TestCase):

    def setUp(self):
        self.currency_euro = Currency.objects.create(
            code='EUR',
            name='Euro',
            symbol='€',
        )

        self.currency_usd = Currency.objects.create(
            code='USD',
            name='USD Dollar',
            symbol='$',
        )

    def test_code_field(self):
        field_code = self.currency_euro._meta.get_field('code')
        self.assertNotEqual(field_code, None)

    def test_name_field(self):
        field_name = self.currency_euro._meta.get_field('name')
        self.assertNotEqual(field_name, None)

    def test_symbol_field(self):
        field_symbol = self.currency_euro._meta.get_field('symbol')
        self.assertNotEqual(field_symbol, None)

    def test_currency_euro(self):
        code = 'EUR'
        name = 'Euro'
        symbol = '€'
        currency = Currency.objects.get(code=code)

        self.assertEqual(currency.code, code)
        self.assertEqual(currency.name, name)
        self.assertEqual(currency.symbol, symbol)

    def test_currency_dollar(self):
        code = 'USD'
        name = 'USD Dollar'
        symbol = '$'
        currency = Currency.objects.get(code=code)

        self.assertEqual(currency.code, code)
        self.assertEqual(currency.name, name)
        self.assertEqual(currency.symbol, symbol)

    def test_currency_code_is_unique(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Currency.objects.create(
                    code='EUR',
                    name='Euro',
                    symbol='€',
                )

    def tearDown(self):
        Currency.objects.all().delete()