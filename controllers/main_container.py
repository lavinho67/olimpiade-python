from PyQt6.QtWidgets import QMainWindow, QStackedWidget, QWidget
from controllers.beranda_controller import BerandaWindow
from controllers.jadwal_controller import JadwalWindow
from controllers.pengumuman_controller import PengumumanWindow
from controllers.riwayat_controller import RiwayatWindow

class MainContainer(QMainWindow):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setWindowTitle("Olimpiade Online")
        self.resize(1000, 700)

        # Main Stacked Widget
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)

        # Initialize Windows as Widgets/Pages
        self.pages = {}
        self._pages_initialized = False
        
    def setup_pages(self):
        """Initialize all menu pages"""
        # Hapus halaman lama jika ada (untuk re-login)
        if self._pages_initialized:
            # Hapus semua widget dari stack
            while self.stacked_widget.count() > 0:
                widget = self.stacked_widget.widget(0)
                self.stacked_widget.removeWidget(widget)
                widget.deleteLater()
            self.pages = {}

        # Buat halaman baru
        self.beranda = BerandaWindow(self.app, self)
        self.jadwal = JadwalWindow(self.app, self)
        self.pengumuman = PengumumanWindow(self.app, self)
        self.riwayat = RiwayatWindow(self.app, self)

        # Add to stack
        self.stacked_widget.addWidget(self.beranda)
        self.stacked_widget.addWidget(self.jadwal)
        self.stacked_widget.addWidget(self.pengumuman)
        self.stacked_widget.addWidget(self.riwayat)
        
        # Store for easy access
        self.pages = {
            'beranda': self.beranda,
            'jadwal': self.jadwal,
            'pengumuman': self.pengumuman,
            'riwayat': self.riwayat
        }
        self._pages_initialized = True

    def switch_page(self, page_name):
        if page_name in self.pages:
            self.stacked_widget.setCurrentWidget(self.pages[page_name])
            # Update title based on page
            self.setWindowTitle(self.pages[page_name].windowTitle())
            
            # Refresh data when switching
            page = self.pages[page_name]
            if hasattr(page, 'refresh_data'):
                page.refresh_data()

    def open_ujian(self, id_pendaftaran):
        """Membuka halaman ujian secara dinamis"""
        from controllers.ujian_controller import UjianWindow
        
        # Jika ada ujian yang sedang berjalan, pastikan dibersihkan dulu
        if 'ujian' in self.pages:
            old_ujian = self.pages.pop('ujian')
            self.stacked_widget.removeWidget(old_ujian)
            old_ujian.deleteLater()
            
        # Buat halaman ujian baru
        self.ujian_page = UjianWindow(self.app, self, id_pendaftaran)
        self.pages['ujian'] = self.ujian_page
        self.stacked_widget.addWidget(self.ujian_page)
        
        # Switch ke halaman ujian
        self.switch_page('ujian')

    def logout(self):
        self.app.logout()
        # Hapus halaman lama
        while self.stacked_widget.count() > 0:
            widget = self.stacked_widget.widget(0)
            self.stacked_widget.removeWidget(widget)
            widget.deleteLater()
        self.pages = {}
        self._pages_initialized = False
        
        # Kembali ke login via app utama
        self.app.show_login()
