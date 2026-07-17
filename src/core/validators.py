"""URL and input validation utilities"""

from urllib.parse import urlparse


class URLValidator:
    """Validates URLs and checks if websites are supported"""

    def __init__(self, supported_sites):
        """Initialize validator

        Args:
            supported_sites (list): List of supported domain names
        """
        self.supported_sites = supported_sites

    def is_valid_url(self, url):
        """Validate URL format

        Args:
            url (str): URL to validate

        Returns:
            bool: True if URL is valid
        """
        try:
            result = urlparse(url)
            return bool(result.scheme and result.netloc)
        except Exception:
            return False

    def is_supported_site(self, url):
        """Check if website is in supported list

        Args:
            url (str): URL to check

        Returns:
            bool: True if website is supported
        """
        try:
            domain = urlparse(url).netloc.lower()
            return any(site in domain for site in self.supported_sites)
        except Exception:
            return False
