from django.db import models


class Currency(models.Model):
    name = models.CharField()
    symbol = models.CharField(max_length=10)
    code = models.CharField(max_length=10, unique=True, primary_key=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Currencies"

    def __str__(self):
        return self.name