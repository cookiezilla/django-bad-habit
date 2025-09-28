from django.urls import path
from .views import (
    UserAccountEmailRegisterView,
    UserAccountEmailLoginView,
    UserAccountLogoutView
)

app_name = "profiles"

urlpatterns = [
    path("email/registration/", UserAccountEmailRegisterView.as_view(), name="email_registration"),
    path("email/login/", UserAccountEmailLoginView.as_view(), name="email_login"),
    path("email/logout/", UserAccountLogoutView.as_view(), name="email_logout"),
]