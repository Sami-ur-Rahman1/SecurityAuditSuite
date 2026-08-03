"""
Dashboard page.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QFrame,
    QGridLayout,
    QVBoxLayout,
)


class StatusCard(QFrame):
    """Simple dashboard status card."""

    def __init__(self, title: str, value: str):
        super().__init__()

        self.setFrameShape(QFrame.StyledPanel)

        self.setStyleSheet("""
            QFrame{
                border:1px solid #C8C8C8;
                border-radius:8px;
                background:white;
            }
        """)

        layout = QVBoxLayout(self)

        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)

        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)

        value_label.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        layout.addWidget(title_label)
        layout.addWidget(value_label)


class DashboardPage(QWidget):

    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout(self)

        title = QLabel("Dashboard")

        title.setStyleSheet("""
            font-size:30px;
            font-weight:bold;
        """)

        subtitle = QLabel(
            "Welcome to Security Audit Suite"
        )

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        grid = QGridLayout()

        grid.addWidget(StatusCard("Total Scans", "0"), 0, 0)
        grid.addWidget(StatusCard("Findings", "0"), 0, 1)
        grid.addWidget(StatusCard("Last Scan", "Never"), 0, 2)

        main_layout.addLayout(grid)

        recent = QLabel(
            "\nRecent Activity\n\n"
            "No scans have been performed yet."
        )

        recent.setStyleSheet("""
            font-size:18px;
        """)

        main_layout.addWidget(recent)
        main_layout.addStretch()