from django.urls import path
from .views import video_info_view

urlpatterns = [
    path("", video_info_view, name="video-detail"),
]
