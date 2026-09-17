"""
Results page.

Displays the results of the most recent security assessment.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QGroupBox,
    QScrollArea,
    QFrame,
)


class FindingCard(QFrame):
    """Displays a single security finding."""

    def __init__(self, finding):
        super().__init__()

        self.setFrameShape(QFrame.StyledPanel)

        self.setStyleSheet("""
            QFrame {
                border: 1px solid #C8C8C8;
                border-radius: 8px;
                background: white;
            }

            QLabel {
                border: none;
            }
        """)

        layout = QVBoxLayout(self)

        title = QLabel(finding.title)
        title.setStyleSheet("""
            font-size: 17px;
            font-weight: bold;
        """)

        severity = QLabel(
            f"Severity: {finding.severity}"
        )

        category = QLabel(
            f"Category: {finding.category}"
        )

        description = QLabel(
            f"Description: {finding.description}"
        )
        description.setWordWrap(True)

        evidence = QLabel(
            f"Evidence: {finding.evidence}"
        )
        evidence.setWordWrap(True)

        recommendation = QLabel(
            f"Recommendation: {finding.recommendation}"
        )
        recommendation.setWordWrap(True)

        layout.addWidget(title)
        layout.addWidget(severity)
        layout.addWidget(category)
        layout.addWidget(description)
        layout.addWidget(evidence)
        layout.addWidget(recommendation)


class ResultsPage(QWidget):
    """Displays the results of a security assessment."""

    def __init__(self):
        super().__init__()

        self.current_result = None

        self.build_ui()

    def build_ui(self):
        """Build the results page interface."""

        main_layout = QVBoxLayout(self)

        title = QLabel("Scan Results")
        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)

        main_layout.addWidget(title)

        self.summary_group = QGroupBox("Assessment Summary")
        summary_layout = QVBoxLayout()

        self.target_label = QLabel("Target: —")
        self.final_url_label = QLabel("Final URL: —")
        self.profile_label = QLabel("Profile: —")
        self.status_label = QLabel("HTTP Status: —")
        self.content_type_label = QLabel("Content Type: —")
        self.findings_label = QLabel("Findings: —")

        summary_layout.addWidget(self.target_label)
        summary_layout.addWidget(self.final_url_label)
        summary_layout.addWidget(self.profile_label)
        summary_layout.addWidget(self.status_label)
        summary_layout.addWidget(self.content_type_label)
        summary_layout.addWidget(self.findings_label)

        self.summary_group.setLayout(summary_layout)
        main_layout.addWidget(self.summary_group)

        findings_group = QGroupBox("Security Findings")
        findings_layout = QVBoxLayout()

        self.findings_container = QWidget()
        self.findings_layout = QVBoxLayout(
            self.findings_container
        )

        self.no_findings_label = QLabel(
            "No scan results available."
        )
        self.no_findings_label.setAlignment(
            Qt.AlignCenter
        )

        self.findings_layout.addWidget(
            self.no_findings_label
        )
        self.findings_layout.addStretch()

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setWidget(
            self.findings_container
        )

        findings_layout.addWidget(scroll_area)
        findings_group.setLayout(findings_layout)

        main_layout.addWidget(findings_group)

    def display_result(self, result):
        """Display a ScanResult object."""

        self.current_result = result

        self.target_label.setText(
            f"Target: {result.target}"
        )

        self.final_url_label.setText(
            f"Final URL: {result.final_url}"
        )

        self.profile_label.setText(
            f"Profile: {result.profile}"
        )

        self.status_label.setText(
            f"HTTP Status: {result.status_code}"
        )

        self.content_type_label.setText(
            f"Content Type: {result.content_type}"
        )

        self.findings_label.setText(
            f"Findings: {len(result.findings)}"
        )

        # Remove previous finding cards.
        while self.findings_layout.count():
            item = self.findings_layout.takeAt(0)

            widget = item.widget()

            if widget:
                widget.deleteLater()

        if not result.findings:
            self.no_findings_label = QLabel(
                "No security findings detected."
            )
            self.no_findings_label.setAlignment(
                Qt.AlignCenter
            )

            self.findings_layout.addWidget(
                self.no_findings_label
            )

        else:
            for finding in result.findings:
                card = FindingCard(finding)
                self.findings_layout.addWidget(card)

        self.findings_layout.addStretch()