# 1 Second//////////////////////////
# import tkinter as tk
# from tkinter import ttk, messagebox, filedialog
# from PIL import Image, ImageTk
# import threading
# import os
# import yt_dlp as youtube_dl  # For handling multiple sites
# import time
# import requests
# from urllib.parse import urlparse
# import re
# from io import BytesIO

# class VideoDownloader:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Universal Video Downloader")
#         self.root.geometry("700x600")
#         self.root.configure(bg="#f0f0f0")
#         self.root.resizable(True, True)
        
#         # Initialize variables
#         self.video_info = None
#         self.download_thread = None
#         self.stop_download = False
        
#         # Supported websites (can be extended)
#         self.supported_sites = [
#             "youtube.com", "youtu.be", "vimeo.com", "dailymotion.com", 
#             "facebook.com", "twitter.com", "instagram.com", "tiktok.com"
#         ]
        
#         # Create GUI elements
#         self.create_widgets()
        
#     def create_widgets(self):
#         """Create and arrange all GUI components"""
#         # Header
#         header_frame = tk.Frame(self.root, bg="#4a86e8", height=80)
#         header_frame.pack(fill=tk.X)
#         header_frame.pack_propagate(False)
        
#         title = tk.Label(header_frame, text="Universal Video Downloader", 
#                         font=("Arial", 20, "bold"), fg="white", bg="#4a86e8")
#         title.pack(pady=20)
        
#         # Main content
#         main_frame = tk.Frame(self.root, bg="#f0f0f0")
#         main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
#         # URL input section
#         url_frame = tk.Frame(main_frame, bg="#f0f0f0")
#         url_frame.pack(fill=tk.X, pady=(0, 20))
        
#         tk.Label(url_frame, text="Video URL:", font=("Arial", 12), 
#                 bg="#f0f0f0").pack(anchor=tk.W)
        
#         self.url_var = tk.StringVar()
#         url_entry = ttk.Entry(url_frame, textvariable=self.url_var, font=("Arial", 11))
#         url_entry.pack(fill=tk.X, pady=(5, 0), ipady=4)
#         url_entry.bind('<Return>', lambda e: self.get_video_info())
        
#         # Supported sites label
#         sites_text = "Supported sites: YouTube, Vimeo, Dailymotion, Facebook, Twitter, Instagram, TikTok"
#         sites_label = tk.Label(url_frame, text=sites_text, font=("Arial", 9), 
#                               bg="#f0f0f0", fg="#666666")
#         sites_label.pack(anchor=tk.W, pady=(5, 0))
        
#         # Buttons frame
#         btn_frame = tk.Frame(main_frame, bg="#f0f0f0")
#         btn_frame.pack(fill=tk.X, pady=(0, 20))
        
#         ttk.Button(btn_frame, text="Get Video Info", 
#                   command=self.get_video_info).pack(side=tk.LEFT, ipadx=10, ipady=5)
        
#         ttk.Button(btn_frame, text="Clear", 
#                   command=self.clear_fields).pack(side=tk.LEFT, ipadx=10, ipady=5, padx=(10, 0))
        
#         # Video info frame
#         info_frame = tk.LabelFrame(main_frame, text="Video Information", font=("Arial", 12, "bold"),
#                                   bg="#f0f0f0", fg="#333333")
#         info_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
#         # Thumbnail
#         self.thumbnail_label = tk.Label(info_frame, bg="#f0f0f0", text="Thumbnail will appear here")
#         self.thumbnail_label.pack(pady=10)
        
#         # Video details
#         details_frame = tk.Frame(info_frame, bg="#f0f0f0")
#         details_frame.pack(fill=tk.X, padx=20, pady=(0, 10))
        
#         self.title_label = tk.Label(details_frame, text="Title: Not loaded", font=("Arial", 11), 
#                                    bg="#f0f0f0", fg="#333333", justify=tk.LEFT, wraplength=500)
#         self.title_label.pack(anchor=tk.W)
        
#         self.duration_label = tk.Label(details_frame, text="Duration: Not loaded", font=("Arial", 11), 
#                                       bg="#f0f0f0", fg="#333333", justify=tk.LEFT)
#         self.duration_label.pack(anchor=tk.W, pady=(5, 0))
        
#         self.source_label = tk.Label(details_frame, text="Source: Not loaded", font=("Arial", 11), 
#                                     bg="#f0f0f0", fg="#333333", justify=tk.LEFT)
#         self.source_label.pack(anchor=tk.W, pady=(5, 0))
        
#         # Download options
#         options_frame = tk.Frame(info_frame, bg="#f0f0f0")
#         options_frame.pack(fill=tk.X, padx=20, pady=(10, 5))
        
#         tk.Label(options_frame, text="Download Options:", font=("Arial", 11, "bold"), 
#                 bg="#f0f0f0", fg="#333333").pack(anchor=tk.W)
        
#         # Quality selection
#         quality_frame = tk.Frame(options_frame, bg="#f0f0f0")
#         quality_frame.pack(fill=tk.X, pady=(10, 5))
        
#         tk.Label(quality_frame, text="Quality:", font=("Arial", 10), 
#                 bg="#f0f0f0", fg="#333333").pack(side=tk.LEFT)
        
#         self.quality_var = tk.StringVar(value="best")
#         qualities = ["best", "1080p", "720p", "480p", "360p", "worst"]
#         quality_dropdown = ttk.Combobox(quality_frame, textvariable=self.quality_var, 
#                                        values=qualities, state="readonly", width=10)
#         quality_dropdown.pack(side=tk.LEFT, padx=(10, 0))
        
#         # Format selection
#         format_frame = tk.Frame(options_frame, bg="#f0f0f0")
#         format_frame.pack(fill=tk.X, pady=(10, 5))
        
#         tk.Label(format_frame, text="Format:", font=("Arial", 10), 
#                 bg="#f0f0f0", fg="#333333").pack(side=tk.LEFT)
        
#         self.format_var = tk.StringVar(value="mp4")
#         formats = ["mp4", "mkv", "webm", "flv"]
#         format_dropdown = ttk.Combobox(format_frame, textvariable=self.format_var, 
#                                       values=formats, state="readonly", width=10)
#         format_dropdown.pack(side=tk.LEFT, padx=(10, 0))
        
#         # Download path
#         path_frame = tk.Frame(options_frame, bg="#f0f0f0")
#         path_frame.pack(fill=tk.X, pady=(10, 5))
        
#         tk.Label(path_frame, text="Download Path:", font=("Arial", 10), 
#                 bg="#f0f0f0", fg="#333333").pack(side=tk.LEFT)
        
#         self.path_var = tk.StringVar(value=os.path.expanduser("~/Downloads"))
#         path_entry = ttk.Entry(path_frame, textvariable=self.path_var, width=40)
#         path_entry.pack(side=tk.LEFT, padx=(10, 5), fill=tk.X, expand=True)
        
#         ttk.Button(path_frame, text="Browse", 
#                   command=self.browse_path).pack(side=tk.LEFT, padx=(5, 0))
        
#         # Download button
#         self.download_btn = ttk.Button(info_frame, text="Download Video", 
#                                       command=self.download_video, state=tk.DISABLED)
#         self.download_btn.pack(pady=10)
        
#         # Cancel button
#         self.cancel_btn = ttk.Button(info_frame, text="Cancel Download", 
#                                     command=self.cancel_download, state=tk.DISABLED)
#         self.cancel_btn.pack(pady=(0, 10))
        
#         # Progress bar
#         self.progress = ttk.Progressbar(self.root, mode='determinate')
#         self.progress.pack(fill=tk.X, padx=30, pady=(0, 20))
        
#         # Status label
#         self.status_label = tk.Label(self.root, text="Enter a video URL and click 'Get Video Info'", 
#                                     font=("Arial", 10), bg="#f0f0f0", fg="#666666")
#         self.status_label.pack(pady=(0, 10))
        
#     def get_video_info(self):
#         """Fetch video information from the provided URL"""
#         url = self.url_var.get().strip()
#         if not url:
#             messagebox.showerror("Error", "Please enter a video URL")
#             return
            
#         # Validate URL format
#         if not self.is_valid_url(url):
#             messagebox.showerror("Error", "Please enter a valid URL")
#             return
            
#         # Check if website is supported
#         if not self.is_supported_site(url):
#             messagebox.showerror("Error", "This website is not supported or may require special handling")
#             return
            
#         # Start progress bar
#         self.progress.config(mode='indeterminate')
#         self.progress.start(10)
#         self.status_label.config(text="Fetching video information...")
        
#         # Run in thread to prevent UI freezing
#         thread = threading.Thread(target=self.fetch_video_data, args=(url,))
#         thread.daemon = True
#         thread.start()
        
#     def fetch_video_data(self, url):
#         """Retrieve video metadata in a separate thread"""
#         try:
#             # Use yt-dlp to extract video info
#             ydl_opts = {
#                 'quiet': True,
#                 'no_warnings': True,
#                 'simulate': True,
#             }
            
#             with youtube_dl.YoutubeDL(ydl_opts) as ydl:
#                 self.video_info = ydl.extract_info(url, download=False)
            
#             # Update UI in the main thread
#             self.root.after(0, self.update_video_info)
            
#         except Exception as e:
#             # Fixed lambda function - capture the exception properly
#             self.root.after(0, lambda error=e: self.show_error(f"Error fetching video: {str(error)}"))
            
#     def update_video_info(self):
#         """Update the UI with video information"""
#         try:
#             # Update labels with video info
#             self.title_label.config(text=f"Title: {self.video_info.get('title', 'Unknown')}")
            
#             # Format duration
#             duration = self.video_info.get('duration', 0)
#             if duration:
#                 minutes, seconds = divmod(duration, 60)
#                 hours, minutes = divmod(minutes, 60)
#                 if hours > 0:
#                     duration_str = f"{hours}:{minutes:02d}:{seconds:02d}"
#                 else:
#                     duration_str = f"{minutes}:{seconds:02d}"
#             else:
#                 duration_str = "Unknown"
                
#             self.duration_label.config(text=f"Duration: {duration_str}")
            
#             # Show source website
#             domain = urlparse(self.video_info['webpage_url']).netloc
#             self.source_label.config(text=f"Source: {domain}")
            
#             # Load and display thumbnail
#             thumbnail_url = self.video_info.get('thumbnail', '')
#             if thumbnail_url:
#                 threading.Thread(target=self.load_thumbnail, args=(thumbnail_url,), daemon=True).start()
#             else:
#                 self.thumbnail_label.config(text="Thumbnail unavailable")
            
#             # Enable download button
#             self.download_btn.config(state=tk.NORMAL)
            
#             # Update status
#             self.status_label.config(text="Video info loaded. Select options and click 'Download'")
            
#         except Exception as e:
#             self.show_error(f"Error updating UI: {str(e)}")
#         finally:
#             self.progress.stop()
            
#     def load_thumbnail(self, thumbnail_url):
#         """Load and display video thumbnail"""
#         try:
#             response = requests.get(thumbnail_url, timeout=10)
#             response.raise_for_status()
            
#             img_data = response.content
#             img = Image.open(BytesIO(img_data))
#             img = img.resize((240, 135), Image.Resampling.LANCZOS)
#             photo = ImageTk.PhotoImage(img)
            
#             # Update UI in main thread
#             self.root.after(0, lambda: self.update_thumbnail(photo))
#         except Exception as e:
#             self.root.after(0, lambda: self.thumbnail_label.config(text="Thumbnail unavailable"))
            
#     def update_thumbnail(self, photo):
#         """Update thumbnail display in UI"""
#         self.thumbnail_label.config(image=photo, text="")
#         self.thumbnail_label.image = photo  # Keep a reference
            
#     def download_video(self):
#         """Initiate video download process"""
#         if not self.video_info:
#             self.show_error("No video information available. Please fetch video info first.")
#             return
            
#         # Get download path
#         download_path = self.path_var.get()
#         if not os.path.exists(download_path):
#             try:
#                 os.makedirs(download_path)
#             except Exception as e:
#                 messagebox.showerror("Error", f"The specified download path is invalid and cannot be created: {str(e)}")
#                 return
            
#         # Start progress bar
#         self.progress.config(mode='determinate', value=0)
#         self.status_label.config(text="Preparing download...")
#         self.download_btn.config(state=tk.DISABLED)
#         self.cancel_btn.config(state=tk.NORMAL)
#         self.stop_download = False
        
#         # Run download in thread
#         self.download_thread = threading.Thread(target=self.perform_download, args=(download_path,))
#         self.download_thread.daemon = True
#         self.download_thread.start()
        
#     def perform_download(self, download_path):
#         """Perform the actual video download in a separate thread"""
#         try:
#             # Configure download options
#             quality = self.quality_var.get()
#             format = self.format_var.get()
            
#             ydl_opts = {
#                 'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
#                 'progress_hooks': [self.on_progress],
#                 'format': self.get_format_string(quality, format),
#             }
            
#             # Download the video
#             with youtube_dl.YoutubeDL(ydl_opts) as ydl:
#                 ydl.download([self.video_info['webpage_url']])
            
#             if not self.stop_download:
#                 # Signal completion
#                 self.root.after(0, self.download_complete)
            
#         except Exception as e:
#             if not self.stop_download:
#                 # Fixed lambda function - capture the exception properly
#                 self.root.after(0, lambda error=e: self.show_error(f"Error downloading video: {str(error)}"))
            
#     def get_format_string(self, quality, format):
#         """Generate format string for yt-dlp based on quality selection"""
#         try:
#             if quality == "best":
#                 return "best"
#             elif quality == "worst":
#                 return "worst"
#             else:
#                 # For specific resolutions
#                 resolution = quality[:-1] if quality.endswith('p') else quality
#                 return f"bestvideo[height<={resolution}]+bestaudio/best"
#         except Exception as e:
#             print(f"Error creating format string: {e}")
#             return "best"  # Fallback to best quality
        
#     def on_progress(self, d):
#         """Handle download progress updates"""
#         if self.stop_download:
#             raise Exception("Download cancelled by user")
            
#         if d['status'] == 'downloading':
#             # Calculate percentage if possible
#             if 'total_bytes' in d and d['total_bytes'] > 0:
#                 percent = d['downloaded_bytes'] / d['total_bytes'] * 100
#                 total_size = d['total_bytes']
#             elif 'total_bytes_estimate' in d and d['total_bytes_estimate'] > 0:
#                 percent = d['downloaded_bytes'] / d['total_bytes_estimate'] * 100
#                 total_size = d['total_bytes_estimate']
#             else:
#                 percent = 0
#                 total_size = 0
                
#             # Update progress in main thread
#             self.root.after(0, lambda: self.update_progress(percent, d['downloaded_bytes'], total_size, d.get('speed', 0)))
        
#     def update_progress(self, percentage, bytes_downloaded, total_size, speed):
#         """Update progress bar and status in UI"""
#         self.progress.config(value=percentage)
        
#         # Format file size for display
#         if total_size > 0:
#             if total_size > 1024*1024:
#                 downloaded = f"{bytes_downloaded/(1024*1024):.1f}MB"
#                 total = f"{total_size/(1024*1024):.1f}MB"
#             else:
#                 downloaded = f"{bytes_downloaded/1024:.1f}KB"
#                 total = f"{total_size/1024:.1f}KB"
                
#             # Format speed for display
#             if speed > 1024*1024:
#                 speed_str = f"{speed/(1024*1024):.1f} MB/s"
#             else:
#                 speed_str = f"{speed/1024:.1f} KB/s"
                
#             self.status_label.config(
#                 text=f"Downloading: {int(percentage)}% complete ({downloaded} of {total}) at {speed_str}")
#         else:
#             self.status_label.config(text="Downloading...")
        
#     def download_complete(self):
#         """Handle download completion"""
#         self.progress.config(value=100)
#         self.status_label.config(text="Download completed successfully!")
#         messagebox.showinfo("Success", "Video downloaded successfully!")
#         self.download_btn.config(state=tk.NORMAL)
#         self.cancel_btn.config(state=tk.DISABLED)
        
#     def cancel_download(self):
#         """Cancel the ongoing download"""
#         self.stop_download = True
#         self.status_label.config(text="Download cancelled")
#         self.progress.stop()
#         self.download_btn.config(state=tk.NORMAL)
#         self.cancel_btn.config(state=tk.DISABLED)
        
#     def browse_path(self):
#         """Open dialog to select download directory"""
#         path = filedialog.askdirectory(initialdir=self.path_var.get())
#         if path:
#             self.path_var.set(path)
            
#     def clear_fields(self):
#         """Reset all fields to their default state"""
#         self.url_var.set("")
#         self.video_info = None
#         self.title_label.config(text="Title: Not loaded")
#         self.duration_label.config(text="Duration: Not loaded")
#         self.source_label.config(text="Source: Not loaded")
#         self.thumbnail_label.config(image='', text="Thumbnail will appear here")
#         if hasattr(self.thumbnail_label, 'image'):
#             self.thumbnail_label.image = None
#         self.download_btn.config(state=tk.DISABLED)
#         self.cancel_btn.config(state=tk.DISABLED)
#         self.progress.config(value=0)
#         self.status_label.config(text="Enter a video URL and click 'Get Video Info'")
        
#     def is_valid_url(self, url):
#         """Validate URL format"""
#         try:
#             result = urlparse(url)
#             return all([result.scheme, result.netloc])
#         except:
#             return False
            
#     def is_supported_site(self, url):
#         """Check if the website is supported"""
#         domain = urlparse(url).netloc.lower()
#         return any(site in domain for site in self.supported_sites)
        
#     def show_error(self, message):
#         """Display error message"""
#         self.progress.stop()
#         messagebox.showerror("Error", message)
#         self.status_label.config(text="Error occurred. Please check the URL and try again.")
#         self.download_btn.config(state=tk.DISABLED)
#         self.cancel_btn.config(state=tk.DISABLED)

# if __name__ == "__main__":
#     root = tk.Tk()
#     app = VideoDownloader(root)
#     root.mainloop()


# 2 Second//////////////////////////


import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import threading
import os
import yt_dlp as youtube_dl  # For handling multiple sites
import time
import requests
from urllib.parse import urlparse
import re
from io import BytesIO

class VideoDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("Video Downloader")
        self.root.geometry("700x600")
        self.root.configure(bg="#f0f0f0")
        self.root.resizable(True, True)
        
        # Initialize variables
        self.video_info = None
        self.download_thread = None
        self.stop_download = False
        
        # Supported websites (can be extended)
        self.supported_sites = [
            "youtube.com", "youtu.be", "vimeo.com", "dailymotion.com", 
            "facebook.com", "twitter.com", "instagram.com", "tiktok.com"
        ]
        
        # Create GUI elements
        self.create_widgets()
        
    def create_widgets(self):
        """Create and arrange all GUI components"""
        # Header
        header_frame = tk.Frame(self.root, bg="#4a86e8", height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title = tk.Label(header_frame, text="Universal Video Downloader", 
                        font=("Arial", 20, "bold"), fg="white", bg="#4a86e8")
        title.pack(pady=20)
        
        # Main content
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # URL input section
        url_frame = tk.Frame(main_frame, bg="#f0f0f0")
        url_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(url_frame, text="Video URL:", font=("Arial", 12), 
                bg="#f0f0f0").pack(anchor=tk.W)
        
        self.url_var = tk.StringVar()
        url_entry = ttk.Entry(url_frame, textvariable=self.url_var, font=("Arial", 11))
        url_entry.pack(fill=tk.X, pady=(5, 0), ipady=4)
        url_entry.bind('<Return>', lambda e: self.get_video_info())
        
        # Supported sites label
        sites_text = "Supported sites: YouTube, Vimeo, Dailymotion, Facebook, Twitter, Instagram, TikTok"
        sites_label = tk.Label(url_frame, text=sites_text, font=("Arial", 9), 
                              bg="#f0f0f0", fg="#666666")
        sites_label.pack(anchor=tk.W, pady=(5, 0))
        
        # Buttons frame
        btn_frame = tk.Frame(main_frame, bg="#f0f0f0")
        btn_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Button(btn_frame, text="Get Video Info", 
                  command=self.get_video_info).pack(side=tk.LEFT, ipadx=10, ipady=5)
        
        ttk.Button(btn_frame, text="Clear", 
                  command=self.clear_fields).pack(side=tk.LEFT, ipadx=10, ipady=5, padx=(10, 0))
        
        # Video info frame
        info_frame = tk.LabelFrame(main_frame, text="Video Information", font=("Arial", 12, "bold"),
                                  bg="#f0f0f0", fg="#333333")
        info_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Thumbnail
        self.thumbnail_label = tk.Label(info_frame, bg="#f0f0f0", text="Thumbnail")
        self.thumbnail_label.pack(pady=10)
        
        # Video details
        details_frame = tk.Frame(info_frame, bg="#f0f0f0")
        details_frame.pack(fill=tk.X, padx=20, pady=(0, 10))
        
        self.title_label = tk.Label(details_frame, text="Title: Not loaded", font=("Arial", 11), 
                                   bg="#f0f0f0", fg="#333333", justify=tk.LEFT, wraplength=500)
        self.title_label.pack(anchor=tk.W)
        
        self.duration_label = tk.Label(details_frame, text="Duration: Not loaded", font=("Arial", 11), 
                                      bg="#f0f0f0", fg="#333333", justify=tk.LEFT)
        self.duration_label.pack(anchor=tk.W, pady=(5, 0))
        
        self.source_label = tk.Label(details_frame, text="Source: Not loaded", font=("Arial", 11), 
                                    bg="#f0f0f0", fg="#333333", justify=tk.LEFT)
        self.source_label.pack(anchor=tk.W, pady=(5, 0))
        
        # Download options
        options_frame = tk.Frame(info_frame, bg="#f0f0f0")
        options_frame.pack(fill=tk.X, padx=20, pady=(10, 5))
        
        tk.Label(options_frame, text="Download Options:", font=("Arial", 11, "bold"), 
                bg="#f0f0f0", fg="#333333").pack(anchor=tk.W)
        
        # Quality selection
        quality_frame = tk.Frame(options_frame, bg="#f0f0f0")
        quality_frame.pack(fill=tk.X, pady=(10, 5))
        
        tk.Label(quality_frame, text="Quality:", font=("Arial", 10), 
                bg="#f0f0f0", fg="#333333").pack(side=tk.LEFT)
        
        self.quality_var = tk.StringVar(value="best")
        qualities = ["best", "1080p", "720p", "480p", "360p", "worst"]
        quality_dropdown = ttk.Combobox(quality_frame, textvariable=self.quality_var, 
                                       values=qualities, state="readonly", width=10)
        quality_dropdown.pack(side=tk.LEFT, padx=(10, 0))
        
        # Format selection
        format_frame = tk.Frame(options_frame, bg="#f0f0f0")
        format_frame.pack(fill=tk.X, pady=(10, 5))
        
        tk.Label(format_frame, text="Format:", font=("Arial", 10), 
                bg="#f0f0f0", fg="#333333").pack(side=tk.LEFT)
        
        self.format_var = tk.StringVar(value="mp4")
        formats = ["mp4", "mkv", "webm", "flv"]
        format_dropdown = ttk.Combobox(format_frame, textvariable=self.format_var, 
                                      values=formats, state="readonly", width=10)
        format_dropdown.pack(side=tk.LEFT, padx=(10, 0))
        
        # Download path
        path_frame = tk.Frame(options_frame, bg="#f0f0f0")
        path_frame.pack(fill=tk.X, pady=(10, 5))
        
        tk.Label(path_frame, text="Download Path:", font=("Arial", 10), 
                bg="#f0f0f0", fg="#333333").pack(side=tk.LEFT)
        
        self.path_var = tk.StringVar(value=os.path.expanduser("~/Downloads"))
        path_entry = ttk.Entry(path_frame, textvariable=self.path_var, width=40)
        path_entry.pack(side=tk.LEFT, padx=(10, 5), fill=tk.X, expand=True)
        
        ttk.Button(path_frame, text="Browse", 
                  command=self.browse_path).pack(side=tk.LEFT, padx=(5, 0))
        
        # Download button
        self.download_btn = ttk.Button(info_frame, text="Download Video", 
                                      command=self.download_video, state=tk.DISABLED)
        self.download_btn.pack(pady=10)
        
        # Cancel button
        self.cancel_btn = ttk.Button(info_frame, text="Cancel Download", 
                                    command=self.cancel_download, state=tk.DISABLED)
        self.cancel_btn.pack(pady=(0, 10))
        
        # Progress bar
        self.progress = ttk.Progressbar(self.root, mode='determinate')
        self.progress.pack(fill=tk.X, padx=30, pady=(0, 20))
        
        # Status label
        self.status_label = tk.Label(self.root, text="Enter a video URL and click 'Get Video Info'", 
                                    font=("Arial", 10), bg="#f0f0f0", fg="#666666")
        self.status_label.pack(pady=(0, 10))
        
        # ///////
    def fetch_video_data(self, url):
        """Retrieve video metadata in a separate thread"""
        try:
            print(f"Attempting to fetch data from: {url}")  # Debug line
            
            # Use yt-dlp to extract video info
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'simulate': True,
            }
            
            with youtube_dl.YoutubeDL(ydl_opts) as ydl:
                self.video_info = ydl.extract_info(url, download=False)
            
            print("Video info successfully fetched")  # Debug line
            print(f"Video title: {self.video_info.get('title', 'Unknown')}")  # Debug line
            
            # Update UI in the main thread
            self.root.after(0, self.update_video_info)
            
        except Exception as e:
            print(f"Error occurred: {str(e)}")  # Debug line
            self.root.after(0, lambda: self.show_error(f"Error fetching video: {str(e)}"))

        # /////
    def get_video_info(self):
        """Fetch video information from the provided URL"""
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a video URL")
            return
            
        # Validate URL format
        if not self.is_valid_url(url):
            messagebox.showerror("Error", "Please enter a valid URL")
            return
            
        # Check if website is supported
        if not self.is_supported_site(url):
            messagebox.showerror("Error", "This website is not supported or may require special handling")
            return
            
        # Start progress bar
        self.progress.config(mode='indeterminate')
        self.progress.start(10)
        self.status_label.config(text="Fetching video information...")
        
        # Run in thread to prevent UI freezing
        thread = threading.Thread(target=self.fetch_video_data, args=(url,))
        thread.daemon = True
        thread.start()
        
    def fetch_video_data(self, url):
        """Retrieve video metadata in a separate thread"""
        try:
            # Use yt-dlp to extract video info
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'simulate': True,
            }
            
            with youtube_dl.YoutubeDL(ydl_opts) as ydl:
                self.video_info = ydl.extract_info(url, download=False)
            
            # Update UI in the main thread
            self.root.after(0, self.update_video_info)
            
        except Exception as e:
            self.root.after(0, lambda: self.show_error(f"Error fetching video: {str(e)}"))
            
    def update_video_info(self):
        """Update the UI with video information"""
        try:
            # Update labels with video info
            self.title_label.config(text=f"Title: {self.video_info.get('title', 'Unknown')}")
            
            # Format duration
            duration = self.video_info.get('duration', 0)
            if duration:
                minutes, seconds = divmod(duration, 60)
                hours, minutes = divmod(minutes, 60)
                if hours > 0:
                    duration_str = f"{hours}:{minutes:02d}:{seconds:02d}"
                else:
                    duration_str = f"{minutes}:{seconds:02d}"
            else:
                duration_str = "Unknown"
                
            self.duration_label.config(text=f"Duration: {duration_str}")
            
            # Show source website
            domain = urlparse(self.video_info['webpage_url']).netloc
            self.source_label.config(text=f"Source: {domain}")
            
            # Load and display thumbnail
            thumbnail_url = self.video_info.get('thumbnail', '')
            if thumbnail_url:
                threading.Thread(target=self.load_thumbnail, args=(thumbnail_url,), daemon=True).start()
            else:
                self.thumbnail_label.config(text="Thumbnail unavailable")
            
            # Enable download button
            self.download_btn.config(state=tk.NORMAL)
            
            # Update status
            self.status_label.config(text="Video info loaded. Select options and click 'Download'")
            
        except Exception as e:
            self.show_error(f"Error updating UI: {str(e)}")
        finally:
            self.progress.stop()
            
    def load_thumbnail(self, thumbnail_url):
        """Load and display video thumbnail"""
        try:
            response = requests.get(thumbnail_url, timeout=10)
            response.raise_for_status()
            
            img_data = response.content
            img = Image.open(BytesIO(img_data))
            img = img.resize((240, 135), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            
            # Update UI in main thread
            self.root.after(0, lambda: self.update_thumbnail(photo))
        except:
            self.root.after(0, lambda: self.thumbnail_label.config(text="Thumbnail unavailable"))
            
    def update_thumbnail(self, photo):
        """Update thumbnail display in UI"""
        self.thumbnail_label.config(image=photo, text="")
        self.thumbnail_label.image = photo  # Keep a reference
            
    def download_video(self):
        """Initiate video download process"""
        if not self.video_info:
            self.show_error("No video information available. Please fetch video info first.")
            return
            
        # Get download path
        download_path = self.path_var.get()
        if not os.path.exists(download_path):
            try:
                os.makedirs(download_path)
            except:
                messagebox.showerror("Error", "The specified download path is invalid and cannot be created")
                return
            
        # Start progress bar
        self.progress.config(mode='determinate', value=0)
        self.status_label.config(text="Preparing download...")
        self.download_btn.config(state=tk.DISABLED)
        self.cancel_btn.config(state=tk.NORMAL)
        self.stop_download = False
        
        # Run download in thread
        self.download_thread = threading.Thread(target=self.perform_download, args=(download_path,))
        self.download_thread.daemon = True
        self.download_thread.start()
        
    def perform_download(self, download_path):
        """Perform the actual video download in a separate thread"""
        try:
            # Configure download options
            quality = self.quality_var.get()
            format = self.format_var.get()
            
            ydl_opts = {
                'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
                'progress_hooks': [self.on_progress],

            }
            # Add format selection only if not using default
            if quality != "best":
                ydl_opts['format'] = self.get_format_string(quality, format)
            
            # Download the video
            with youtube_dl.YoutubeDL(ydl_opts) as ydl:
                ydl.download([self.video_info['webpage_url']])
        
            if not self.stop_download:
            # Signal completion
                self.root.after(0, self.download_complete)
            
        except Exception as e:
            if not self.stop_download:
                self.root.after(0, lambda: self.show_error(f"Error downloading video: {str(e)}"))
            
    def get_format_string(self, quality, format):
        # """Generate format string for yt-dlp based on quality selection"""
        if quality == "best":
         return f"bestvideo[ext={format}]+bestaudio[ext=m4a]/best[ext={format}]/best"
        elif quality == "worst":
            return f"worstvideo[ext={format}]+worstaudio/best[ext={format}]/worst"
        else:
        # Extract resolution number (remove 'p' from '720p', '1080p', etc.)
            resolution = quality[:-1] if quality.endswith('p') else quality
            return f"bestvideo[height<={resolution}][ext={format}]+bestaudio[ext=m4a]/best[height<={resolution}][ext={format}]/best"
        
    def on_progress(self, d):
        """Handle download progress updates"""
        if self.stop_download:
            raise Exception("Download cancelled by user")
            
        if d['status'] == 'downloading':
            # Calculate percentage if possible
            if 'total_bytes' in d and d['total_bytes'] > 0:
                percent = d['downloaded_bytes'] / d['total_bytes'] * 100
                total_size = d['total_bytes']
            elif 'total_bytes_estimate' in d and d['total_bytes_estimate'] > 0:
                percent = d['downloaded_bytes'] / d['total_bytes_estimate'] * 100
                total_size = d['total_bytes_estimate']
            else:
                percent = 0
                total_size = 0
                
            # Update progress in main thread
            self.root.after(0, lambda: self.update_progress(percent, d['downloaded_bytes'], total_size, d['speed']))
        
    def update_progress(self, percentage, bytes_downloaded, total_size, speed):
        """Update progress bar and status in UI"""
        self.progress.config(value=percentage)
        
        # Format file size for display
        if total_size > 0:
            if total_size > 1024*1024:
                downloaded = f"{bytes_downloaded/(1024*1024):.1f}MB"
                total = f"{total_size/(1024*1024):.1f}MB"
            else:
                downloaded = f"{bytes_downloaded/1024:.1f}KB"
                total = f"{total_size/1024:.1f}KB"
                
            # Format speed for display
            if speed > 1024*1024:
                speed_str = f"{speed/(1024*1024):.1f} MB/s"
            else:
                speed_str = f"{speed/1024:.1f} KB/s"
                
            self.status_label.config(
                text=f"Downloading: {int(percentage)}% complete ({downloaded} of {total}) at {speed_str}")
        else:
            self.status_label.config(text="Downloading...")
        
    def download_complete(self):
        """Handle download completion"""
        self.progress.config(value=100)
        self.status_label.config(text="Download completed successfully!")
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
        if hasattr(self.thumbnail_label, 'image'):
            self.thumbnail_label.image = None
        self.download_btn.config(state=tk.DISABLED)
        self.cancel_btn.config(state=tk.DISABLED)
        self.progress.config(value=0)
        self.status_label.config(text="Enter a video URL and click 'Get Video Info'")
        
    def is_valid_url(self, url):
        """Validate URL format"""
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc])
        except:
            return False
            
    def is_supported_site(self, url):
        """Check if the website is supported"""
        domain = urlparse(url).netloc.lower()
        return any(site in domain for site in self.supported_sites)
        
    def show_error(self, message):
        """Display error message"""
        self.progress.stop()
        messagebox.showerror("Error", message)
        self.status_label.config(text="Error occurred. Please check the URL and try again.")
        self.download_btn.config(state=tk.DISABLED)
        self.cancel_btn.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = VideoDownloader(root)
    root.mainloop()