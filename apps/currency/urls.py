from rest_framework import routers
from django.urls import path

from .views import CurrencyAPIView

app_name = "currency"

urlpatterns = [
    path("", CurrencyAPIView.as_view(), name="list"),
]