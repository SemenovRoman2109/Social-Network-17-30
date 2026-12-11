from django.urls import path
from .views import *

urlpatterns = [
    path("", PostView.as_view(), name = "main"),
    path("profile/<int:profile_id>/", ProfileView.as_view(), name = "profile"),
    path("create/", CreatePostView.as_view(), name = "create_post"),
]