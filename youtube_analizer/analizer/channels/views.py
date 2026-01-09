from django.shortcuts import render
from .services import ChannelService


def channel_info_view(request):
	username = request.GET.get("username", "").strip()
	channel = None

	if username:
		service = ChannelService()
		channel = service.get_channel_info(username)

	return render(
		request,
		"analizer/channel.html",
		{
			"username": username,
			"channel": channel,
		}
	)
