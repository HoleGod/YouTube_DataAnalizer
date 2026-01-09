def parse_search_item(item: dict):
	kind = item["id"]["kind"]

	if kind == "youtube#playlist":
		pid = item["id"]["playlistId"]
		return {
			"type": "playlist",
			"id": pid,
			"title": item["snippet"]["title"],
			"url": f"https://www.youtube.com/playlist?list={pid}"
		}

	if kind == "youtube#video":
		vid = item["id"]["videoId"]
		return {
			"type": "video",
			"id": vid,
			"title": item["snippet"]["title"],
			"url": f"https://www.youtube.com/watch?v={vid}"
		}

	if kind == "youtube#channel":
		cid = item["id"]["channelId"]
		return {
			"type": "channel",
			"id": cid,
			"title": item["snippet"]["title"],
			"url": f"https://www.youtube.com/channel/{cid}"
		}

	return None
