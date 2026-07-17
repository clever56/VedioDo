"""Utility functions for formatting display values"""


def format_duration(seconds):
    """Format duration in seconds to HH:MM:SS format

    Args:
        seconds (int): Duration in seconds

    Returns:
        str: Formatted duration string
    """
    if not seconds:
        return "Unknown"

    hours, remainder = divmod(int(seconds), 3600)
    minutes, secs = divmod(remainder, 60)

    if hours > 0:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes}:{secs:02d}"


def format_file_size(bytes_size):
    """Format bytes to human-readable file size

    Args:
        bytes_size (int): Size in bytes

    Returns:
        str: Formatted size string
    """
    if bytes_size == 0:
        return "0 B"

    size_names = ("B", "KB", "MB", "GB", "TB")
    size = float(bytes_size)

    i = 0
    while size >= 1024 and i < len(size_names) - 1:
        size /= 1024
        i += 1

    if i == 0:  # Bytes
        return f"{int(size)} {size_names[i]}"
    else:
        return f"{size:.1f} {size_names[i]}"
