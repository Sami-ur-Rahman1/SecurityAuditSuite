
"""
Cookie security analysis.

Performs passive checks against response cookies.
"""

from models.finding import Finding


class CookieAnalyzer:
    """Analyze security attributes of HTTP cookies."""

    def analyze(self, cookies) -> list[Finding]:
        """
        Analyze cookies from an HTTP response.

        Args:
            cookies: Cookies collected by requests.

        Returns:
            list[Finding]: Cookie security findings.
        """

        findings = []

        for cookie in cookies:

            cookie_name = cookie.name

            # Read cookie attributes.
            secure = cookie.secure

            rest_attributes = getattr(
                cookie,
                "_rest",
                {}
            )

            http_only = any(
                key.lower() == "httponly"
                for key in rest_attributes
            )

            same_site = None

            for key, value in rest_attributes.items():

                if key.lower() == "samesite":
                    same_site = value
                    break

            # Secure attribute.
            if not secure:

                findings.append(
                    Finding(
                        title=f"Cookie Missing Secure Attribute: {cookie_name}",
                        severity="Medium",
                        category="Cookie Security",
                        description=(
                            f"The cookie '{cookie_name}' does not "
                            "have the Secure attribute."
                        ),
                        recommendation=(
                            "Enable the Secure attribute for cookies "
                            "that contain sensitive information and "
                            "are transmitted over HTTPS."
                        ),
                        evidence=(
                            f"Cookie '{cookie_name}' has Secure=False."
                        ),
                    )
                )

            # HttpOnly attribute.
            if not http_only:

                findings.append(
                    Finding(
                        title=f"Cookie Missing HttpOnly Attribute: {cookie_name}",
                        severity="Medium",
                        category="Cookie Security",
                        description=(
                            f"The cookie '{cookie_name}' does not "
                            "have the HttpOnly attribute."
                        ),
                        recommendation=(
                            "Enable HttpOnly for cookies that do not "
                            "need to be accessed by JavaScript."
                        ),
                        evidence=(
                            f"Cookie '{cookie_name}' does not "
                            "have the HttpOnly attribute."
                        ),
                    )
                )

            # SameSite attribute.
            if not same_site:

                findings.append(
                    Finding(
                        title=f"Cookie Missing SameSite Attribute: {cookie_name}",
                        severity="Low",
                        category="Cookie Security",
                        description=(
                            f"The cookie '{cookie_name}' does not "
                            "specify a SameSite policy."
                        ),
                        recommendation=(
                            "Configure SameSite appropriately, such "
                            "as Lax or Strict, according to the "
                            "application's requirements."
                        ),
                        evidence=(
                            f"Cookie '{cookie_name}' has no "
                            "SameSite attribute."
                        ),
                    )
                )

        return findings