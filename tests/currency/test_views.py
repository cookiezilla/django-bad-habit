from django.test import TestCase
from django.urls import reverse

from apps.currency.models import Currency


class CurrencyViewTestCase(TestCase):

    def setUp(self):
        Currency.objects.create(
            code='EUR',
            name='Euro',
            symbol='€',
        )

        Currency.objects.create(
            code='USD',
            name='USD Dollar',
            symbol='$',
        )

    def test_get_all_currencies(self):
        response = self.client.get(reverse('currency:list'))
        data = response.data

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(data), 2)

    def tearDown(self):
        Currency.objects.all().delete()