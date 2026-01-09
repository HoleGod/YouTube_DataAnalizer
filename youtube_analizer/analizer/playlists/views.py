from django.shortcuts import render
from .services import PlaylistService


def playlists_view(request):
	channel_id = request.GET.get("channelId", "").strip()
	playlists = []

	if channel_id:
		service = PlaylistService()
		playlists = service.get_playlists_info(channel_id)

	return render(
		request,
		"analizer/playlists.html",
		{
			"channel_id": channel_id,
			"playlists": playlists,
		}
	)


def playlist_detail_view(request, playlist_id):
	service = PlaylistService()
	playlist = service.get_playlist_info(playlist_id)

	return render(
		request,
		"analizer/playlist.html",
		{
			"playlist": playlist,
		}
	)
