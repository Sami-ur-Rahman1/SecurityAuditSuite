"""
Scan result model.

Represents the complete result of a security assessment.
"""

from dataclasses import dataclass, field
from typing import Dict, List

from models.finding import Finding


@dataclass
class ScanResult:
    """Represents the complete result of a security assessment."""

    target: str
    final_url: str
    profile: str
    status_code: int
    content_type: str
    headers: Dict[str, str] = field(default_factory=dict)
    findings: List[Finding] = field(default_factory=list)

    def to_dict(self) -> dict:
        """Convert the scan result to a dictionary."""

        return {
            "target": self.target,
            "final_url": self.final_url,
            "profile": self.profile,
            "status_code": self.status_code,
            "content_type": self.content_type,
            "headers": self.headers,
            "findings": [
                finding.to_dict()
                for finding in self.findings
            ],
        }