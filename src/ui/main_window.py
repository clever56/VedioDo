"""GUI components and main window for VedioDo application"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import threading

from core.downloader import VideoDownloader
from core.video_fetcher import VideoFetcher
from core.validators import URLValidator
from utils.constants import UI_COLORS, SUPPORTED_SITES, QUALITY_OPTIONS, FORMAT_OPTIONS
from utils.formatters import format_file_size, format_duration


class VideoDownloaderApp:
    """Main application window and UI logic"""

    def __init__(self, root):
        """Initialize the application"""
        self.root = root
        self.root.title("VedioDo - Universal Video Downloader")
        self.root.geometry("800x700")
        self.root.configure(bg=UI_COLORS['bg_primary'])
        self.root.resizable(True, True)

        # Initialize state
        self.video_info = None
        self.download_thread = None
        self.stop_download = False
        self.thumbnail_photo = None

        # Initialize components
        self.fetcher = VideoFetcher()
        self.downloader = VideoDownloader()
        self.validator = URLValidator(SUPPORTED_SITES)

        # Build UI
        self._create_widgets()

    def _create_widgets(self):
        """Create and arrange all GUI components"""
        self._create_header()
        self._create_main_content()
        self._create_status_bar()

    def _create_header(self):
        """Create header section"""
        header_frame = tk.Frame(self.root, bg=UI_COLORS['header'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)

        title = tk.Label(
            header_frame,
            text="🎬 Universal Video Downloader",
            font=("Arial", 22, "bold"),
            fg="white",
            bg=UI_COLORS['header']
        )
        title.pack(pady=20)

    def _create_main_content(self):
        """Create main content area"""
        main_frame = tk.Frame(self.root, bg=UI_COLORS['bg_primary'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)

        # URL input section
        self._create_url_input_section(main_frame)

        # Video info section
        self._create_video_info_section(main_frame)

        # Download options section
        self._create_download_options_section(main_frame)

        # Control buttons
        self._create_control_buttons(main_frame)

    def _create_url_input_section(self, parent):
        """Create URL input section"""
        url_frame = tk.Frame(parent, bg=UI_COLORS['bg_primary'])
        url_frame.pack(fill=tk.X, pady=(0, 20))

        tk.Label(
            url_frame,
            text="Video URL:",
            font=("Arial", 12, "bold"),
            bg=UI_COLORS['bg_primary']
        ).pack(anchor=tk.W)

        self.url_var = tk.StringVar()
        url_entry = ttk.Entry(url_frame, textvariable=self.url_var, font=("Arial", 11))
        url_entry.pack(fill=tk.X, pady=(5, 0), ipady=6)
        url_entry.bind('<Return>', lambda e: self.get_video_info())

        # Supported sites info
        sites_text = f"Supported: {', '.join(SUPPORTED_SITES)}"
        sites_label = tk.Label(
            url_frame,
            text=sites_text,
            font=("Arial", 9),
            bg=UI_COLORS['bg_primary'],
            fg=UI_COLORS['text_secondary']
        )
        sites_label.pack(anchor=tk.W, pady=(5, 0))

        # Get info button
        ttk.Button(
            url_frame,
            text="Get Video Info",
            command=self.get_video_info
        ).pack(anchor=tk.W, pady=(10, 0))

    def _create_video_info_section(self, parent):
        """Create video information display section"""
        info_frame = tk.LabelFrame(
            parent,
            text="Video Information",
            font=("Arial", 12, "bold"),
            bg=UI_COLORS['bg_primary'],
            fg=UI_COLORS['text_primary']
        )
        info_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))

        # Thumbnail
        self.thumbnail_label = tk.Label(
            info_frame,
            bg=UI_COLORS['bg_secondary'],
            text="Thumbnail will appear here",
            font=("Arial", 10),
            height=8
        )
        self.thumbnail_label.pack(pady=10, padx=10, fill=tk.BOTH)

        # Video details
        details_frame = tk.Frame(info_frame, bg=UI_COLORS['bg_primary'])
        details_frame.pack(fill=tk.X, padx=20, pady=(0, 10))

        self.title_label = tk.Label(
            details_frame,
            text="Title: Not loaded",
            font=("Arial", 11, "bold"),
            bg=UI_COLORS['bg_primary'],
            fg=UI_COLORS['text_primary'],
            justify=tk.LEFT,
            wraplength=500
        )
        self.title_label.pack(anchor=tk.W)

        self.duration_label = tk.Label(
            details_frame,
            text="Duration: Not loaded",
            font=("Arial", 10),
            bg=UI_COLORS['bg_primary'],
            fg=UI_COLORS['text_secondary'],
            justify=tk.LEFT
        )
        self.duration_label.pack(anchor=tk.W, pady=(5, 0))

        self.source_label = tk.Label(
            details_frame,
            text="Source: Not loaded",
            font=("Arial", 10),
            bg=UI_COLORS['bg_primary'],
            fg=UI_COLORS['text_secondary'],
            justify=tk.LEFT
        )
        self.source_label.pack(anchor=tk.W, pady=(5, 0))

    def _create_download_options_section(self, parent):
        """Create download options section"""
        options_frame = tk.LabelFrame(
            parent,
            text="Download Options",
            font=("Arial", 11, "bold"),
            bg=UI_COLORS['bg_primary'],
            fg=UI_COLORS['text_primary']
        )
        options_frame.pack(fill=tk.X, pady=(0, 20))

        # Quality selection
        quality_frame = tk.Frame(options_frame, bg=UI_COLORS['bg_primary'])
        quality_frame.pack(fill=tk.X, padx=20, pady=(15, 10))

        tk.Label(
            quality_frame,
            text="Quality:",
            font=("Arial", 10, "bold"),
            bg=UI_COLORS['bg_primary']
        ).pack(side=tk.LEFT, padx=(0, 10))

        self.quality_var = tk.StringVar(value="best")
        quality_dropdown = ttk.Combobox(
            quality_frame,
            textvariable=self.quality_var,
            values=QUALITY_OPTIONS,
            state="readonly",
            width=12
        )
        quality_dropdown.pack(side=tk.LEFT)

        # Format selection
        format_frame = tk.Frame(options_frame, bg=UI_COLORS['bg_primary'])
        format_frame.pack(fill=tk.X, padx=20, pady=(0, 10))

        tk.Label(
            format_frame,
            text="Format:",
            font=("Arial", 10, "bold"),
            bg=UI_COLORS['bg_primary']
        ).pack(side=tk.LEFT, padx=(0, 10))

        self.format_var = tk.StringVar(value="mp4")
        format_dropdown = ttk.Combobox(
            format_frame,
            textvariable=self.format_var,
            values=FORMAT_OPTIONS,
            state="readonly",
            width=12
        )
        format_dropdown.pack(side=tk.LEFT)

        # Download path
        path_frame = tk.Frame(options_frame, bg=UI_COLORS['bg_primary'])
        path_frame.pack(fill=tk.X, padx=20, pady=(0, 15))

        tk.Label(
            path_frame,
            text="Save to:",
            font=("Arial", 10, "bold"),
            bg=UI_COLORS['bg_primary']
        ).pack(side=tk.LEFT, padx=(0, 10))

        self.path_var = tk.StringVar(value=os.path.expanduser("~/Downloads"))
        path_entry = ttk.Entry(path_frame, textvariable=self.path_var, width=35)
        path_entry.pack(side=tk.LEFT, padx=(0, 10), fill=tk.X, expand=True)

        ttk.Button(
            path_frame,
            text="Browse",
            command=self.browse_path
        ).pack(side=tk.LEFT)

    def _create_control_buttons(self, parent):
        """Create control buttons"""
        button_frame = tk.Frame(parent, bg=UI_COLORS['bg_primary'])
        button_frame.pack(fill=tk.X, pady=(0, 20))

        self.download_btn = ttk.Button(
            button_frame,
            text="📥 Download Video",
            command=self.download_video,
            state=tk.DISABLED
        )
        self.download_btn.pack(side=tk.LEFT, ipadx=10, ipady=5, padx=(0, 10))

        self.cancel_btn = ttk.Button(
            button_frame,
            text="⏹ Cancel",
            command=self.cancel_download,
            state=tk.DISABLED
        )
        self.cancel_btn.pack(side=tk.LEFT, ipadx=10, ipady=5, padx=(0, 10))

        ttk.Button(
            button_frame,
            text="🔄 Clear",
            command=self.clear_fields
        ).pack(side=tk.LEFT, ipadx=10, ipady=5)

        # Progress bar
        self.progress = ttk.Progressbar(parent, mode='determinate', length=400)
        self.progress.pack(fill=tk.X, pady=(0, 10))

    def _create_status_bar(self):
        """Create status bar"""
        self.status_label = tk.Label(
            self.root,
            text="Ready. Enter a video URL and click 'Get Video Info'",
            font=("Arial", 9),
            bg=UI_COLORS['bg_primary'],
            fg=UI_COLORS['text_secondary']
        )
        self.status_label.pack(pady=(0, 10), padx=10)

    def get_video_info(self):
        """Fetch and display video information"""
        url = self.url_var.get().strip()

        if not url:
            messagebox.showerror("Error", "Please enter a video URL")
            return

        if not self.validator.is_valid_url(url):
            messagebox.showerror("Error", "Please enter a valid URL")
            return

        if not self.validator.is_supported_site(url):
            messagebox.showerror(
                "Error",
                "This website is not supported or may require special handling"
            )
            return

        self.progress.config(mode='indeterminate')
        self.progress.start(10)
        self.status_label.config(text="Fetching video information...")

        thread = threading.Thread(target=self._fetch_video_data, args=(url,))
        thread.daemon = True
        thread.start()

    def _fetch_video_data(self, url):
        """Retrieve video metadata in a separate thread"""
        try:
            self.video_info = self.fetcher.fetch_info(url)
            self.root.after(0, self._update_video_info)
        except Exception as e:
            self.root.after(0, lambda: self._show_error(f"Error fetching video: {str(e)}"))

    def _update_video_info(self):
        """Update the UI with video information"""
        try:
            if not self.video_info:
                return

            # Update labels
            title = self.video_info.get('title', 'Unknown')
            self.title_label.config(text=f"Title: {title}")

            duration = self.video_info.get('duration', 0)
            duration_str = format_duration(duration) if duration else "Unknown"
            self.duration_label.config(text=f"Duration: {duration_str}")

            source = self.video_info.get('source', 'Unknown')
            self.source_label.config(text=f"Source: {source}")

            # Load thumbnail
            thumbnail_url = self.video_info.get('thumbnail', '')
            if thumbnail_url:
                thread = threading.Thread(
                    target=self._load_thumbnail,
                    args=(thumbnail_url,),
                    daemon=True
                )
                thread.start()

            # Enable download button
            self.download_btn.config(state=tk.NORMAL)
            self.status_label.config(text="Video info loaded. Select options and click 'Download'")

        except Exception as e:
            self._show_error(f"Error updating UI: {str(e)}")
        finally:
            self.progress.stop()

    def _load_thumbnail(self, thumbnail_url):
        """Load and display video thumbnail"""
        try:
            from PIL import Image, ImageTk
            import requests
            from io import BytesIO

            response = requests.get(thumbnail_url, timeout=10)
            response.raise_for_status()

            img_data = response.content
            img = Image.open(BytesIO(img_data))
            img = img.resize((300, 169), Image.Resampling.LANCZOS)
            self.thumbnail_photo = ImageTk.PhotoImage(img)

            self.root.after(0, lambda: self._update_thumbnail())
        except Exception:
            self.root.after(
                0,
                lambda: self.thumbnail_label.config(text="Thumbnail unavailable")
            )

    def _update_thumbnail(self):
        """Update thumbnail display"""
        if self.thumbnail_photo:
            self.thumbnail_label.config(image=self.thumbnail_photo, text="")
            self.thumbnail_label.image = self.thumbnail_photo

    def download_video(self):
        """Initiate video download process"""
        if not self.video_info:
            self._show_error("No video information available. Please fetch video info first.")
            return

        download_path = self.path_var.get()
        if not os.path.exists(download_path):
            try:
                os.makedirs(download_path)
            except Exception as e:
                messagebox.showerror(
                    "Error",
                    f"Cannot create download path: {str(e)}"
                )
                return

        self.progress.config(mode='determinate', value=0)
        self.status_label.config(text="Preparing download...")
        self.download_btn.config(state=tk.DISABLED)
        self.cancel_btn.config(state=tk.NORMAL)
        self.stop_download = False

        self.download_thread = threading.Thread(
            target=self._perform_download,
            args=(download_path,)
        )
        self.download_thread.daemon = True
        self.download_thread.start()

    def _perform_download(self, download_path):
        """Perform the actual video download"""
        try:
            quality = self.quality_var.get()
            format_ext = self.format_var.get()
            url = self.video_info['webpage_url']

            self.downloader.download(
                url,
                download_path,
                quality,
                format_ext,
                self._on_progress
            )

            if not self.stop_download:
                self.root.after(0, self._download_complete)

        except Exception as e:
            if not self.stop_download:
                self.root.after(0, lambda: self._show_error(f"Error downloading video: {str(e)}"))

    def _on_progress(self, percentage, downloaded_bytes, total_size, speed):
        """Handle download progress updates"""
        self.root.after(
            0,
            lambda: self._update_progress(percentage, downloaded_bytes, total_size, speed)
        )

    def _update_progress(self, percentage, downloaded_bytes, total_size, speed):
        """Update progress bar and status"""
        self.progress.config(value=percentage)

        if total_size > 0:
            downloaded_str = format_file_size(downloaded_bytes)
            total_str = format_file_size(total_size)
            speed_str = format_file_size(speed) + "/s"

            self.status_label.config(
                text=f"Downloading: {int(percentage)}% ({downloaded_str} of {total_str}) at {speed_str}"
            )
        else:
            self.status_label.config(text="Downloading...")

    def _download_complete(self):
        """Handle download completion"""
        self.progress.config(value=100)
        self.status_label.config(text="✅ Download completed successfully!")
        messagebox.showinfo("Success", "Video downloaded successfully!")
        self.download_btn.config(state=tk.NORMAL)
        self.cancel_btn.config(state=tk.DISABLED)

    def cancel_download(self):
        """Cancel the ongoing download"""
        self.stop_download = True
        self.status_label.config(text="Download cancelled")
        self.progress.stop()
        self.download_btn.config(state=tk.NORMAL)
        self.cancel_btn.config(state=tk.DISABLED)

    def browse_path(self):
        """Open dialog to select download directory"""
        path = filedialog.askdirectory(initialdir=self.path_var.get())
        if path:
            self.path_var.set(path)

    def clear_fields(self):
        """Reset all fields to their default state"""
        self.url_var.set("")
        self.video_info = None
        self.title_label.config(text="Title: Not loaded")
        self.duration_label.config(text="Duration: Not loaded")
        self.source_label.config(text="Source: Not loaded")
        self.thumbnail_label.config(image='', text="Thumbnail will appear here")
        self.thumbnail_photo = None
        self.download_btn.config(state=tk.DISABLED)
        self.cancel_btn.config(state=tk.DISABLED)
        self.progress.config(value=0)
        self.status_label.config(text="Ready. Enter a video URL and click 'Get Video Info'")

    def _show_error(self, message):
        """Display error message and reset UI"""
        self.progress.stop()
        messagebox.showerror("Error", message)
        self.status_label.config(text="Error occurred. Please check the URL and try again.")
        self.download_btn.config(state=tk.DISABLED)
        self.cancel_btn.config(state=tk.DISABLED)
