#!/usr/bin/env python3
"""
VedioDo - Universal Video Downloader
Main entry point for the application
"""

import tkinter as tk
from ui.main_window import VideoDownloaderApp


def main():
    """Initialize and run the application"""
    root = tk.Tk()
    app = VideoDownloaderApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
