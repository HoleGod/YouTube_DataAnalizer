from analizer.youtube.client import YouTubeClient
from dotenv import load_dotenv
from .schemas import VideoSchema
import os

load_dotenv()
api_key = os.getenv("API_KEY")

class VideoService:
    def __init__(self):
        self.yt = YouTubeClient(api_key)
        
    def get_video_info(self, video_id: str):
        data = self.yt.get(
            "videos",
            {
                "part": "snippet,statistics,contentDetails",
                "id": video_id,
            }
        )
        
        if not data['items']:
            return None
        
        item = data['items'][0]
        snippet = item["snippet"]
        stats = item["statistics"]
        content = item.get("contentDetails", {})

        return {
            "id": video_id,
            "title": snippet["title"],
            "channel": snippet["channelTitle"],
            "description": snippet.get("description", ""),
            "publishedAt": snippet.get("publishedAt", ""),
            "tags": snippet.get("tags", []),
            "views": int(stats.get("viewCount", 0)),
            "likes": int(stats.get("likeCount", 0)),
            "dislikes": int(stats.get("dislikeCount", 0)),
            "comments": int(stats.get("commentCount", 0)),
            "duration": content.get("duration", ""),
            "thumbnail": snippet["thumbnails"]["high"]["url"] if "high" in snippet["thumbnails"] else "",
        }
