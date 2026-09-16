"""
Worker for running security scans in a background thread.
"""

from PySide6.QtCore import QObject, Signal

from scanner.scanner_engine import ScannerEngine


class ScanWorker(QObject):
    """Runs ScannerEngine outside the main GUI thread."""

    progress = Signal(int)
    status = Signal(str)
    log = Signal(str)
    result = Signal(object)
    error = Signal(str)
    finished = Signal()

    def __init__(self, url: str, profile: str):
        super().__init__()

        self.url = url
        self.profile = profile
        self._running = True

    def run(self):
        """Run the security assessment."""

        try:
            if not self._running:
                return

            self.status.emit("Starting assessment...")
            self.log.emit(f"Target: {self.url}")
            self.progress.emit(10)

            if not self._running:
                return

            self.status.emit("Connecting to target...")
            self.log.emit("Connecting to target...")
            self.log.emit("Sending HTTP request...")
            self.progress.emit(30)

            engine = ScannerEngine(
                self.url,
                self.profile
            )

            result = engine.run()

            if not self._running:
                return

            self.progress.emit(80)
            self.status.emit("Processing results...")

            self.log.emit(
                f"HTTP status: {result.status_code}"
            )

            self.result.emit(result)

            self.progress.emit(100)
            self.status.emit("Assessment completed.")
            self.log.emit(
                "Assessment completed successfully."
            )

        except Exception as exc:
            self.error.emit(str(exc))

        finally:
            self.finished.emit()

    def stop(self):
        """Request the worker to stop."""

        self._running = False