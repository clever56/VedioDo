"""Application constants and configuration"""

# UI Color scheme
UI_COLORS = {
    'bg_primary': '#f0f0f0',
    'bg_secondary': '#e0e0e0',
    'header': '#4a86e8',
    'text_primary': '#333333',
    'text_secondary': '#666666',
}

# Supported video websites
SUPPORTED_SITES = [
    "youtube.com",
    "youtu.be",
    "vimeo.com",
    "dailymotion.com",
    "facebook.com",
    "twitter.com",
    "instagram.com",
    "tiktok.com",
]

# Quality options
QUALITY_OPTIONS = [
    "best",
    "1080p",
    "720p",
    "480p",
    "360p",
    "worst",
]

# Format options
FORMAT_OPTIONS = [
    "mp4",
    "mkv",
    "webm",
    "flv",
]

# Download settings
THUMBNAIL_TIMEOUT = 10  # seconds
THUMBNAIL_SIZE = (300, 169)  # width, height
