from django.shortcuts import render
from .services import VideoService

def video_info_view(request):
    video_id = request.GET.get("video_id", "").strip()
    video = None

    if video_id:
        service = VideoService()
        video = service.get_video_info(video_id)

    return render(
        request,
        "analizer/video.html",
        {
            "video_id": video_id,
            "video": video,
        }
    )
