"""
Main application window.
"""

from unittest import result

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QSplitter,
    QStackedWidget,
    QLabel,
    QWidget,
    QVBoxLayout,
    QStatusBar,
    QToolBar,
)

# Import pages
from gui.dashboard import DashboardPage
from gui.scan_page import ScanPage
from gui.results_page import ResultsPage


class MainWindow(QMainWindow):
    """
    Main window of the Security Audit Suite.
    """

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Security Audit Suite")
        self.resize(1300, 750)

        self.create_menu()
        self.create_toolbar()
        self.create_statusbar()
        self.create_ui()

    def show_scan_results(self, result):
        """Display scan results on the Results page."""

        self.results_page.display_result(result)
        self.stack.setCurrentWidget(self.results_page)
        self.sidebar.setCurrentRow(2)

    def create_menu(self):
        """Create the application menu."""

        menu = self.menuBar()

        menu.addMenu("File")
        menu.addMenu("Scan")
        menu.addMenu("Reports")
        menu.addMenu("Settings")
        menu.addMenu("Help")

    def create_toolbar(self):
        """Create the top toolbar."""

        toolbar = QToolBar("Toolbar")
        toolbar.setMovable(False)

        self.addToolBar(toolbar)

    def create_statusbar(self):
        """Create the bottom status bar."""

        status = QStatusBar()
        status.showMessage("Ready")

        self.setStatusBar(status)

    def create_ui(self):
        """Create the main application layout."""

        splitter = QSplitter(Qt.Horizontal)

        # -----------------------------
        # Sidebar
        # -----------------------------
        self.sidebar = QListWidget()
        self.sidebar.setFixedWidth(220)

        pages = [
            "🏠 Dashboard",
            "🌐 New Scan",
            "📊 Results",
            "📁 History",
            "📄 Reports",
            "⚙ Settings",
            "ℹ About",
        ]

        for page in pages:
            QListWidgetItem(page, self.sidebar)

        # -----------------------------
        # Main Pages
        # -----------------------------
        self.stack = QStackedWidget()

        self.dashboard_page = DashboardPage()
        self.scan_page = ScanPage()
        self.results_page = ResultsPage()

        self.stack.addWidget(self.dashboard_page)
        self.stack.addWidget(self.scan_page)
        self.stack.addWidget(self.results_page)
        self.scan_page.result_ready.connect(self.show_scan_results)

        # Temporary placeholder pages
        placeholders = [
            "History",
            "Reports",
            "Settings",
            "About",
        ]

        for page in placeholders:

            widget = QWidget()

            layout = QVBoxLayout(widget)

            label = QLabel(f"{page}\n\nComing Soon")

            label.setAlignment(Qt.AlignCenter)

            label.setStyleSheet("""
                QLabel{
                    font-size:24px;
                    font-weight:bold;
                }
            """)

            layout.addWidget(label)

            self.stack.addWidget(widget)

        # -----------------------------
        # Navigation
        # -----------------------------
        self.sidebar.currentRowChanged.connect(
            self.stack.setCurrentIndex
        )

        self.sidebar.setCurrentRow(0)

        splitter.addWidget(self.sidebar)
        splitter.addWidget(self.stack)

        splitter.setStretchFactor(0, 0)
        splitter.setStretchFactor(1, 1)

        self.setCentralWidget(splitter)