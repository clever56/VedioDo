"""Video download handling"""

import yt_dlp
import os


class VideoDownloader:
    """Handles video downloading with progress tracking"""

    def __init__(self):
        """Initialize downloader"""
        self.stop_download = False
        self._progress_callback = None

    def download(self, url, download_path, quality, format_ext, progress_callback=None):
        """Download video from URL

        Args:
            url (str): Video URL
            download_path (str): Directory to save video
            quality (str): Video quality (best, 1080p, 720p, etc.)
            format_ext (str): Output format (mp4, mkv, webm, flv)
            progress_callback (callable): Function to call with progress updates

        Raises:
            Exception: If download fails
        """
        self._progress_callback = progress_callback
        self.stop_download = False

        ydl_opts = {
            'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
            'progress_hooks': [self._on_progress],
            'quiet': False,
            'no_warnings': True,
        }

        # Add format if not best quality
        if quality != "best":
            ydl_opts['format'] = self._get_format_string(quality, format_ext)

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

    def _get_format_string(self, quality, format_ext):
        """Generate format string for yt-dlp

        Args:
            quality (str): Video quality
            format_ext (str): File format extension

        Returns:
            str: Format string for yt-dlp
        """
        if quality == "best":
            return f"bestvideo[ext={format_ext}]+bestaudio[ext=m4a]/best[ext={format_ext}]/best"
        elif quality == "worst":
            return f"worstvideo[ext={format_ext}]+worstaudio/best[ext={format_ext}]/worst"
        else:
            # Extract resolution number (720p -> 720)
            resolution = quality[:-1] if quality.endswith('p') else quality
            return (
                f"bestvideo[height<={resolution}][ext={format_ext}]+bestaudio[ext=m4a]/"
                f"best[height<={resolution}][ext={format_ext}]/best"
            )

    def _on_progress(self, progress_data):
        """Handle download progress updates

        Args:
            progress_data (dict): Progress information from yt-dlp
        """
        if self.stop_download:
            raise Exception("Download cancelled by user")

        if progress_data['status'] == 'downloading':
            # Calculate percentage
            total_bytes = progress_data.get('total_bytes')
            if not total_bytes:
                total_bytes = progress_data.get('total_bytes_estimate')

            if total_bytes and total_bytes > 0:
                downloaded = progress_data.get('downloaded_bytes', 0)
                percent = (downloaded / total_bytes) * 100
                speed = progress_data.get('speed', 0)
            else:
                percent = 0
                downloaded = progress_data.get('downloaded_bytes', 0)
                total_bytes = 0
                speed = progress_data.get('speed', 0)

            if self._progress_callback:
                self._progress_callback(percent, downloaded, total_bytes, speed)

    def cancel(self):
        """Cancel the download"""
        self.stop_download = True
