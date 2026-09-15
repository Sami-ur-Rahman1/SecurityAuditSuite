"""
Security finding model.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Finding:
    """Represents a single security assessment finding."""

    title: str
    severity: str
    category: str
    description: str
    recommendation: str
    evidence: str = ""
    references: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        """Convert the finding to a dictionary."""

        return {
            "title": self.title,
            "severity": self.severity,
            "category": self.category,
            "description": self.description,
            "recommendation": self.recommendation,
            "evidence": self.evidence,
            "references": self.references,
        }