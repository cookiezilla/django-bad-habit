from rest_framework import routers
from django.urls import path

from .views import (
    HabitTemplateListView,
    HabitListCreateView,
    #HabitCreateView,
    HabitDeleteView
)

app_name = 'habits'

urlpatterns = [
    path("templates/", HabitTemplateListView.as_view(), name="list-templates"),
    path("", HabitListCreateView.as_view(), name="list-create"),
    path("<int:pk>/", HabitDeleteView.as_view(), name="delete"),
]