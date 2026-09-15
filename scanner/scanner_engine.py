"""
Core scanner engine.

Performs passive security checks against an authorized web target.
"""

from urllib.parse import urlparse

import requests


class ScannerEngine:
    """
    Coordinates passive security checks.

    The engine currently performs a basic HTTP request and
    returns structured scan information.
    """

    def __init__(self, url: str, profile: str = "Standard Scan"):
        self.url = url
        self.profile = profile

    def run(self):
        """
        Execute the assessment.

        Returns:
            dict: Structured scan result.
        """

        self._validate_url()

        response = requests.get(
            self.url,
            timeout=15,
            allow_redirects=True,
            headers={
                "User-Agent": "SecurityAuditSuite/1.0"
            },
        )

        return {
            "target": self.url,
            "final_url": response.url,
            "profile": self.profile,
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "content_type": response.headers.get(
                "Content-Type", ""
            ),
            "findings": [],
        }

    def _validate_url(self):
        """Validate the target URL."""

        parsed = urlparse(self.url)

        if parsed.scheme not in ("http", "https"):
            raise ValueError(
                "URL must begin with http:// or https://"
            )

        if not parsed.netloc:
            raise ValueError(
                "The target URL is missing a hostname."
            )