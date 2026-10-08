from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Reel:
    reel_id: str
    title: str = ""
    caption: str = ""
    published_at: Optional[datetime] = None
    duration_seconds: float = 0.0
    views: float = 0.0
    likes: float = 0.0
    comments: float = 0.0
    shares: float = 0.0
    saves: float = 0.0
    reach: Optional[float] = None
    impressions: Optional[float] = None
    watch_time_seconds: Optional[float] = None
    average_watch_time_seconds: Optional[float] = None
    followers_gained: Optional[float] = None
    followers_at_publish: Optional[float] = None
    hashtags: str = ""
    category: str = "Other"
    audio_name: str = ""
    is_original_audio: Optional[bool] = None
    source: str = "import"
    imported_at: Optional[datetime] = None
