# VedioDo - Universal Video Downloader

A Python-based GUI application for downloading videos from multiple platforms including YouTube, Vimeo, TikTok, Instagram, and more.

## Features

- **Multi-platform support**: Download from YouTube, Vimeo, Dailymotion, Facebook, Twitter, Instagram, TikTok
- **Quality selection**: Choose video quality (Best, 1080p, 720p, 480p, 360p, Worst)
- **Format selection**: Download in MP4, MKV, WebM, or FLV formats
- **Custom save location**: Choose where to save downloaded videos
- **Real-time progress tracking**: Monitor download progress with percentage and speed
- **Thumbnail preview**: View video thumbnail before downloading
- **Video information**: Display title, duration, and source

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone https://github.com/clever56/VedioDo.git
cd VedioDo
```

### Step 2: Create Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install FFmpeg

**Windows (using Chocolatey):**
```bash
choco install ffmpeg
```

**Linux (Debian/Ubuntu):**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Linux (Fedora/RHEL/CentOS):**
```bash
sudo dnf install ffmpeg
```

### Step 5: Verify Installation

```bash
ffmpeg -version
```

## Usage

Run the application:

```bash
python src/main.py
```

1. Enter a video URL in the input field
2. Click "Get Video Info" to fetch metadata
3. Select desired quality and format
4. Choose download location (defaults to ~/Downloads)
5. Click "Download Video" to start

## Project Structure

```
VedioDo/
├── src/
│   ├── main.py              # Application entry point
│   ├── ui/
│   │   └── main_window.py   # GUI components and layout
│   ├── core/
│   │   ├── downloader.py    # Download logic
│   │   ├── video_fetcher.py # Video metadata fetching
│   │   └── validators.py    # URL and input validation
│   └── utils/
│       ├── constants.py     # Constants and configurations
│       ├── formatters.py    # Duration and size formatting
│       └── logger.py        # Logging utilities
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── .gitignore              # Git ignore rules
```

## Dependencies

- **yt-dlp**: Video downloading library
- **tkinter**: GUI framework (usually included with Python)
- **Pillow**: Image processing for thumbnails
- **requests**: HTTP library for thumbnail downloads

## Troubleshooting

### FFmpeg not found
- Ensure FFmpeg is installed and added to system PATH
- Restart your terminal/IDE after installation

### Download fails for specific websites
- Some websites may have anti-scraping measures
- Try updating yt-dlp: `pip install --upgrade yt-dlp`
- Check website terms of service

### Thumbnail not loading
- Network connectivity issue
- Website thumbnail URL may have changed
- Application will continue without thumbnail

## License

MIT License - Feel free to use this project for personal or educational purposes.

## Contributing

Feel free to submit issues or pull requests to improve the project.
