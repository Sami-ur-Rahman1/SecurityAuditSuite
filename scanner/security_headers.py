"""
Security header analysis.

Performs passive checks against HTTP response headers.
"""


class SecurityHeaderAnalyzer:
    """Analyze HTTP response security headers."""

    SECURITY_HEADERS = {
        "Content-Security-Policy": {
            "severity": "Medium",
            "category": "Security Headers",
            "description": (
                "Content-Security-Policy is not present."
            ),
            "recommendation": (
                "Define an appropriate Content Security Policy "
                "to reduce the risk of XSS and other content "
                "injection attacks."
            ),
        },
        "Strict-Transport-Security": {
            "severity": "Medium",
            "category": "Security Headers",
            "description": (
                "Strict-Transport-Security is not present."
            ),
            "recommendation": (
                "Enable HTTP Strict Transport Security (HSTS) "
                "when the application is intended to be served "
                "over HTTPS."
            ),
        },
        "X-Content-Type-Options": {
            "severity": "Low",
            "category": "Security Headers",
            "description": (
                "X-Content-Type-Options is not present."
            ),
            "recommendation": (
                "Set X-Content-Type-Options to 'nosniff' "
                "to reduce MIME-type sniffing risks."
            ),
        },
        "X-Frame-Options": {
            "severity": "Low",
            "category": "Security Headers",
            "description": (
                "X-Frame-Options is not present."
            ),
            "recommendation": (
                "Set an appropriate X-Frame-Options policy "
                "or use frame-ancestors in Content Security "
                "Policy to control framing."
            ),
        },
        "Referrer-Policy": {
            "severity": "Low",
            "category": "Security Headers",
            "description": (
                "Referrer-Policy is not present."
            ),
            "recommendation": (
                "Define a Referrer-Policy that limits "
                "unnecessary referrer information."
            ),
        },
        "Permissions-Policy": {
            "severity": "Low",
            "category": "Security Headers",
            "description": (
                "Permissions-Policy is not present."
            ),
            "recommendation": (
                "Define a Permissions-Policy to restrict "
                "unnecessary browser features."
            ),
        },
    }

    def analyze(self, headers: dict) -> list:
        """
        Analyze HTTP response headers.

        Args:
            headers: HTTP response headers.

        Returns:
            list: Security findings.
        """

        findings = []

        normalized_headers = {
            key.lower(): value
            for key, value in headers.items()
        }

        for header_name, details in self.SECURITY_HEADERS.items():

            if header_name.lower() not in normalized_headers:

                finding = {
                    "title": (
                        f"Missing {header_name}"
                    ),
                    "severity": details["severity"],
                    "category": details["category"],
                    "description": details["description"],
                    "recommendation": details["recommendation"],
                    "evidence": (
                        f"{header_name} was not present "
                        "in the HTTP response."
                    ),
                }

                findings.append(finding)

        return findings