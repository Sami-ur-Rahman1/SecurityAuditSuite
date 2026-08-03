"""
Application initialization.

This module creates the QApplication object and starts the
Security Audit Suite desktop application.
"""

import sys

from PySide6.QtWidgets import QApplication

from gui.main_window import MainWindow


def run() -> int:
    """
    Create and run the Qt application.

    Returns:
        int: Exit code returned by Qt.
    """
    app = QApplication(sys.argv)

    app.setApplicationName("Security Audit Suite")
    app.setOrganizationName("Sami-ur-Rahman1")

    window = MainWindow()
    window.show()

    return app.exec()