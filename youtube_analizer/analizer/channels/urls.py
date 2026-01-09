from django.contrib import admin
from django.urls import path
from .views import channel_info_view

urlpatterns = [
    path('', channel_info_view, name="channel_info"),
]
