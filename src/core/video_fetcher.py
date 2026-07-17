"""Video metadata fetching using yt-dlp"""

import yt_dlp
from urllib.parse import urlparse


class VideoFetcher:
    """Handles fetching video metadata from various sources"""

    def __init__(self):
        """Initialize video fetcher"""
        self.ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'simulate': True,
        }

    def fetch_info(self, url):
        """Fetch video information from URL

        Args:
            url (str): Video URL

        Returns:
            dict: Video information containing title, duration, thumbnail, etc.

        Raises:
            Exception: If video info cannot be fetched
        """
        with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
            video_info = ydl.extract_info(url, download=False)

        return {
            'title': video_info.get('title', 'Unknown'),
            'duration': video_info.get('duration', 0),
            'thumbnail': video_info.get('thumbnail', ''),
            'webpage_url': video_info.get('webpage_url', url),
            'source': urlparse(video_info.get('webpage_url', url)).netloc,
        }
