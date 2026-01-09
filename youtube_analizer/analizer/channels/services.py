from analizer.youtube.client import YouTubeClient
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("API_KEY")

class ChannelService:
	def __init__(self):
		self.yt = YouTubeClient(api_key)

	def get_channel_info(self, username: str):
		data = self.yt.get(
			"channels",
			{
				"part": "snippet,contentDetails,statistics",
				"forUsername": username,
			}
		)
		
		if not data['items']:
			return None
		
		item = data["items"][0]

		snippet = item["snippet"]
		stats = item["statistics"]

		return {
			"channel_id": item["id"],
			"title": snippet["title"],
			"description": snippet["description"],
			"published_at": snippet["publishedAt"],

			"subscribers": int(stats.get("subscriberCount", 0)),
			"views": int(stats.get("viewCount", 0)),
			"videos_count": int(stats.get("videoCount", 0)),
		}