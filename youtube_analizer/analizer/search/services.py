from analizer.youtube.client import YouTubeClient 
from dotenv import load_dotenv 
import os 
from analizer.youtube.query import parse_search_item

load_dotenv() 
api_key = os.getenv("API_KEY")

class SearchService:
	def __init__(self):
		self.yt = YouTubeClient(api_key)

	def get_search_info(self, query: str, max_results: int = 10):
		data = self.yt.get(
			"search",
			{
				"part": "snippet",
				"q": query,
				"maxResults": max_results,
				"type": "video,playlist,channel"
			}
		)

		if not data.get("items"):
			return []

		result = []

		for item in data["items"]:
			parsed = parse_search_item(item)
			if parsed:
				result.append(parsed)

		return result
