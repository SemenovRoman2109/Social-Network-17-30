from django.urls import path
from .views import *

urlpatterns = [
    path("settings/", SettingsView.as_view(), name = "settings"),
    path("settings/update/image/", UpdateProfileImageView.as_view(), name = "update_profile_image"),
    path("settings/update/password/", UpdateProfilePasswordView.as_view(), name = "update_profile_password"),
]