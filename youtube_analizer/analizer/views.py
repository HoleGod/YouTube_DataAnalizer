from django.shortcuts import render
from django.urls import reverse

def render_home(request):
	items = [
		{
			'title': 'Videos',
			'url': reverse('video-detail'),
		},
		{
			'title': 'Search',
			'url': reverse('search'),
		},
		{
			'title': 'Playlists',
			'url': reverse('playlists'),
		},
		{
			'title': 'Channels',
			'url': reverse('channel_info'),
		},
	]

	return render(request, "analizer/home.html", {
		'items': items
	})
