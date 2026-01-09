from django.contrib import admin
from django.urls import path
from .views import search_view

urlpatterns = [
    path('', search_view, name="search"),
]
