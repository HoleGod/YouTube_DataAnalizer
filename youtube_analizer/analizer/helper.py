from dotenv import load_dotenv, find_dotenv
from googleapiclient.discovery import build
import os
import re

load_dotenv()

API_KEY = os.getenv("API_KEY")

youtube = build('youtube', 'v3', developerKey=API_KEY)

request = youtube.channels().list(
    part='contentDetails, statistics',
    forUsername='schafer5',
)

response = request.execute()

for k, v in response.items():
    print(f"{k}: {v}\n")
    
cid = response['items'][0]['id']
print(cid)
print("\n")

pl_request = youtube.playlistItems().list(
    part='contentDetails',
    playlistId='PL-osiE80TeTtoQCKZ03TU5fNfx2UY6U4p',
    maxResults=50,
) 

vid_lst = []
pl_response = pl_request.execute()

for item in pl_response['items']:
    vid_lst.append(item['contentDetails']['videoId'])
    

vid_request = youtube.videos().list(
    part='contentDetails',
    id=",".join(vid_lst),
)

hours_re = re.compile(r'(\d+)H')
minutes_re = re.compile(r'(\d+)M')
seconds_re = re.compile(r'(\d+)S')



vid_response = vid_request.execute()
for item in vid_response['items']:
    print(f"{item}\n")
    c = item['contentDetails']['caption']
    d = item['contentDetails']['duration']
    
    H = int(hours_re.search(d).group(1)) if hours_re.search(d) else 0
    M = int(minutes_re.search(d).group(1)) if minutes_re.search(d) else 0
    S = int(seconds_re.search(d).group(1)) if seconds_re.search(d) else 0
    

    print(f"duration: {H}:{M}:{S}\n")


'''
pl_request = youtube.playlists().list(
    part='contentDetails, snippet',
    channelId='UCCezIgC97PvUuR4_gbFUs5g',
) 

pl_response = pl_request.execute()

for item in pl_response['items']:
    print(item)
    print()
'''