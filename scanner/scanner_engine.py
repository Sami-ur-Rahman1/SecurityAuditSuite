from urllib import response

from scanner.cookies import CookieAnalyzer
"""
Core scanner engine.

Performs passive security checks against an authorized web target.
"""

from urllib.parse import urlparse

import requests

from models.scan_result import ScanResult
from scanner.security_headers import SecurityHeaderAnalyzer


class ScannerEngine:
    """
    Coordinates passive security checks.

    The engine currently performs an HTTP request and
    analyzes security-related response headers.
    """

    def __init__(self, url: str, profile: str = "Standard Scan"):
        self.url = url
        self.profile = profile

    def run(self) -> ScanResult:
        """
        Execute the assessment.

        Returns:
            ScanResult: Structured security assessment result.
        """

        self._validate_url()

        session = requests.Session()

        session.headers.update({
            "User-Agent": "SecurityAuditSuite/1.0"
        })

        response = session.get(
            self.url,
            timeout=15,
            allow_redirects=True,
        )

        # Security Header Analysis
        header_analyzer = SecurityHeaderAnalyzer()

        findings = header_analyzer.analyze(
            dict(response.headers)
        )

        # Cookie Analysis
        cookie_analyzer = CookieAnalyzer()

        cookie_findings = cookie_analyzer.analyze(
            session.cookies
        )

        findings.extend(cookie_findings)

        return ScanResult(
            target=self.url,
            final_url=response.url,
            profile=self.profile,
            status_code=response.status_code,
            content_type=response.headers.get(
                "Content-Type",
                ""
            ),
            headers=dict(response.headers),
            findings=findings,
        )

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