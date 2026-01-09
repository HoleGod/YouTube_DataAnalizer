from analizer.youtube.client import YouTubeClient 
from dotenv import load_dotenv 
import os 

load_dotenv() 
api_key = os.getenv("API_KEY")

class PlaylistService:
	def __init__(self):
		self.yt = YouTubeClient(api_key)

	def get_playlists_info(self, channelId: str):
		data = self.yt.get(
			"playlists",
			{
				"part": "snippet,contentDetails",
				"channelId": channelId,
				"maxResults": 50
			}
		)

		if not data.get("items"):
			return []

		result = []

		for item in data["items"]:
			playlist_id = item["id"]

			result.append({
				"id": playlist_id,
				"title": item["snippet"]["title"],
				"description": item["snippet"].get("description"),
    			"thumbnail": item["snippet"]["thumbnails"]["high"]["url"],
				"videos_count": item["contentDetails"]["itemCount"],
				"url": f"https://www.youtube.com/playlist?list={playlist_id}"
			})

		return result

	def get_playlist_info(self, playlist_id: str):
		data = self.yt.get(
			"playlists",
			{
				"part": "snippet,contentDetails",
				"id": playlist_id
			}
		)

		if not data.get("items"):
			return None

		item = data["items"][0]

		return {
			"id": item["id"],
			"title": item["snippet"]["title"],
			"description": item["snippet"].get("description"),
			"channel_id": item["snippet"]["channelId"],
			"channel_title": item["snippet"]["channelTitle"],
			"published_at": item["snippet"]["publishedAt"],
			"videos_count": item["contentDetails"]["itemCount"],
			"thumbnail": item["snippet"]["thumbnails"]["high"]["url"],
			"url": f"https://www.youtube.com/playlist?list={item['id']}"
		}
