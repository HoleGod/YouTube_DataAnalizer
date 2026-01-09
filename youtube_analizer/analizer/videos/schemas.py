from pydantic import BaseModel
from typing import List, Optional

class VideoSchema(BaseModel):
    id: str
    title: str
    channel: str
    description: Optional[str]
    publishedAt: Optional[str]
    tags: Optional[List[str]]
    views: int
    likes: Optional[int]
    dislikes: Optional[int]
    comments: Optional[int]
    duration: Optional[str]
    thumbnail: Optional[str]
