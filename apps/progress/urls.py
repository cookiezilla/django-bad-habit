from django.urls import path

from .views import (
    ProgressFailureUpdateView,
    ProgressDetailView
)

app_name = 'progress'

urlpatterns = [
    path("habit/failure/", ProgressFailureUpdateView.as_view(), name="update_failure"),
    path("habit/<int:pk>/", ProgressDetailView.as_view(), name="detail"),
]