"""
Scan Page
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QProgressBar,
    QComboBox,
    QVBoxLayout,
    QHBoxLayout,
    QGroupBox,
    QFormLayout,
)


class ScanPage(QWidget):
    """Main page for creating a new security assessment."""

    def __init__(self):
        super().__init__()

        self.build_ui()

    def build_ui(self):

        main_layout = QVBoxLayout(self)

        # -------------------------------------------------
        # Title
        # -------------------------------------------------

        title = QLabel("New Security Assessment")

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        main_layout.addWidget(title)

        # -------------------------------------------------
        # Target
        # -------------------------------------------------

        target_group = QGroupBox("Target")

        target_layout = QFormLayout()

        self.url_input = QLineEdit()

        self.url_input.setPlaceholderText(
            "https://example.com"
        )

        target_layout.addRow("Target URL:", self.url_input)

        self.profile = QComboBox()

        self.profile.addItems([
            "Quick Scan",
            "Standard Scan",
            "Comprehensive Scan"
        ])

        target_layout.addRow("Scan Profile:", self.profile)

        target_group.setLayout(target_layout)

        main_layout.addWidget(target_group)

        # -------------------------------------------------
        # Buttons
        # -------------------------------------------------

        button_layout = QHBoxLayout()

        self.start_button = QPushButton("▶ Start Assessment")

        self.stop_button = QPushButton("■ Stop")

        self.stop_button.setEnabled(False)

        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)

        main_layout.addLayout(button_layout)

        # -------------------------------------------------
        # Progress
        # -------------------------------------------------

        progress_group = QGroupBox("Progress")

        progress_layout = QVBoxLayout()

        self.progress = QProgressBar()

        self.progress.setValue(0)

        self.status = QLabel("Ready")

        progress_layout.addWidget(self.progress)
        progress_layout.addWidget(self.status)

        progress_group.setLayout(progress_layout)

        main_layout.addWidget(progress_group)

        # -------------------------------------------------
        # Activity Log
        # -------------------------------------------------

        log_group = QGroupBox("Activity Log")

        log_layout = QVBoxLayout()

        self.log = QTextEdit()

        self.log.setReadOnly(True)

        self.log.append("Waiting to start assessment...")

        log_layout.addWidget(self.log)

        log_group.setLayout(log_layout)

        main_layout.addWidget(log_group)

        main_layout.addStretch()