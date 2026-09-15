"""
Scan Page
"""

from PySide6.QtCore import QThread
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
    QMessageBox,
)

from workers.scan_worker import ScanWorker


class ScanPage(QWidget):
    """Main page for creating a new security assessment."""

    def __init__(self):
        super().__init__()

        self.thread = None
        self.worker = None

        self.build_ui()
        self.connect_signals()

    def build_ui(self):
        """Build the scan page interface."""

        main_layout = QVBoxLayout(self)

        # ---------------------------------------------
        # Title
        # ---------------------------------------------

        title = QLabel("New Security Assessment")

        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)

        main_layout.addWidget(title)

        # ---------------------------------------------
        # Target
        # ---------------------------------------------

        target_group = QGroupBox("Target")

        target_layout = QFormLayout()

        self.url_input = QLineEdit()

        self.url_input.setPlaceholderText(
            "https://example.com"
        )

        target_layout.addRow(
            "Target URL:",
            self.url_input
        )

        self.profile = QComboBox()

        self.profile.addItems([
            "Quick Scan",
            "Standard Scan",
            "Comprehensive Scan"
        ])

        target_layout.addRow(
            "Scan Profile:",
            self.profile
        )

        target_group.setLayout(target_layout)

        main_layout.addWidget(target_group)

        # ---------------------------------------------
        # Buttons
        # ---------------------------------------------

        button_layout = QHBoxLayout()

        self.start_button = QPushButton(
            "▶ Start Assessment"
        )

        self.stop_button = QPushButton(
            "■ Stop"
        )

        self.stop_button.setEnabled(False)

        button_layout.addWidget(
            self.start_button
        )

        button_layout.addWidget(
            self.stop_button
        )

        main_layout.addLayout(button_layout)

        # ---------------------------------------------
        # Progress
        # ---------------------------------------------

        progress_group = QGroupBox("Progress")

        progress_layout = QVBoxLayout()

        self.progress = QProgressBar()

        self.progress.setValue(0)

        self.status = QLabel("Ready")

        progress_layout.addWidget(
            self.progress
        )

        progress_layout.addWidget(
            self.status
        )

        progress_group.setLayout(
            progress_layout
        )

        main_layout.addWidget(
            progress_group
        )

        # ---------------------------------------------
        # Activity Log
        # ---------------------------------------------

        log_group = QGroupBox("Activity Log")

        log_layout = QVBoxLayout()

        self.log = QTextEdit()

        self.log.setReadOnly(True)

        self.log.append(
            "Waiting to start assessment..."
        )

        log_layout.addWidget(
            self.log
        )

        log_group.setLayout(
            log_layout
        )

        main_layout.addWidget(
            log_group
        )

        main_layout.addStretch()

    def connect_signals(self):
        """Connect buttons to their functions."""

        self.start_button.clicked.connect(
            self.start_scan
        )

        self.stop_button.clicked.connect(
            self.stop_scan
        )

    def start_scan(self):
        """Start the security assessment."""

        url = self.url_input.text().strip()

        profile = self.profile.currentText()

        if not url:
            QMessageBox.warning(
                self,
                "Missing URL",
                "Please enter a target URL."
            )

            return

        # Reset interface
        self.progress.setValue(0)

        self.log.clear()

        self.log.append(
            "Preparing security assessment..."
        )

        self.status.setText(
            "Starting assessment..."
        )

        # Disable/enable controls
        self.start_button.setEnabled(False)

        self.stop_button.setEnabled(True)

        self.url_input.setEnabled(False)

        self.profile.setEnabled(False)

        # Create thread
        self.thread = QThread()

        # Create worker
        self.worker = ScanWorker(
            url,
            profile
        )

        # Move worker to thread
        self.worker.moveToThread(
            self.thread
        )

        # ---------------------------------------------
        # Thread connections
        # ---------------------------------------------

        self.thread.started.connect(
            self.worker.run
        )

        self.worker.progress.connect(
            self.progress.setValue
        )

        self.worker.status.connect(
            self.status.setText
        )

        self.worker.log.connect(
            self.log.append
        )

        self.worker.result.connect(
            self.handle_result
        )

        self.worker.error.connect(
            self.handle_error
        )

        self.worker.finished.connect(
            self.thread.quit
        )

        self.worker.finished.connect(
            self.worker.deleteLater
        )

        self.thread.finished.connect(
            self.thread.deleteLater
        )

        self.thread.finished.connect(
            self.scan_finished
        )

        # Start the thread
        self.thread.start()

    def stop_scan(self):
        """Request the running assessment to stop."""

        if self.worker:

            self.worker.stop()

            self.status.setText(
                "Stopping assessment..."
            )

            self.log.append(
                "Stop requested by user."
            )

            self.stop_button.setEnabled(
                False
            )

    def handle_result(self, result):
        """Handle the completed scan result."""

        self.log.append("")

        self.log.append(
            "----- Scan Results -----"
        )

        self.log.append(
            f"Final URL: {result['final_url']}"
        )

        self.log.append(
            f"HTTP Status: {result['status_code']}"
        )

        self.log.append(
            f"Content Type: {result['content_type']}"
        )

        self.log.append(
            f"Findings: {len(result['findings'])}"
        )

    def handle_error(self, message):
        """Handle scan errors."""

        self.status.setText(
            "Assessment failed."
        )

        self.log.append(
            f"ERROR: {message}"
        )

        QMessageBox.critical(
            self,
            "Assessment Error",
            message
        )

    def scan_finished(self):
        """Restore the interface after the scan."""

        self.start_button.setEnabled(True)

        self.stop_button.setEnabled(False)

        self.url_input.setEnabled(True)

        self.profile.setEnabled(True)

        self.worker = None

        self.thread = None