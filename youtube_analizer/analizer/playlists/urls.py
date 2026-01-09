from django.urls import path
from .views import playlists_view, playlist_detail_view

urlpatterns = [
	path("", playlists_view, name="playlists"),
	path("<str:playlist_id>/", playlist_detail_view, name="playlist_detail"),
]
