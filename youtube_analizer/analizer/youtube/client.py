import requests

class YouTubeClient:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url =  "https://www.googleapis.com/youtube/v3"
        
    def get(self, endpoint: str, params: dict):
        params["key"] = self.api_key
        
        response = requests.get(
            f"{self.base_url}/{endpoint}",
            params=params,
            timeout=10
        )
        
        response.raise_for_status()
        return response.json()