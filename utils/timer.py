from PyQt6.QtCore import QTimer, pyqtSignal, QObject

class UjianTimer(QObject):
    time_updated = pyqtSignal(int)
    time_finished = pyqtSignal()

    def __init__(self, duration_seconds):
        super().__init__()
        self.total_seconds = duration_seconds
        self.remaining = self.total_seconds
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)

    def start(self):
        """Mulai timer"""
        if not self.timer.isActive():
            self.timer.start(1000)

    def update_timer(self):
        self.remaining -= 1
        self.time_updated.emit(self.remaining)
        if self.remaining <= 0:
            self.timer.stop()
            self.time_finished.emit()

    def get_time_string(self):
        hours = self.remaining // 3600
        minutes = (self.remaining % 3600) // 60
        seconds = self.remaining % 60
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        return f"{minutes:02d}:{seconds:02d}"

    def stop(self):
        self.timer.stop()