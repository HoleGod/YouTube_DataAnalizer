from django.contrib import admin
from django.urls import path, include
from .views import render_home

urlpatterns = [
    path("", render_home, name="index"),
    path("video/", include("analizer.videos.urls")),
    path("search/", include("analizer.search.urls")),
    path("playlists/", include("analizer.playlists.urls")),
    path("channels/", include("analizer.channels.urls")),
]
