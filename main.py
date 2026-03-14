import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from PyQt6.QtCore import Qt
from database import Database

class OlimpiadeApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.app.setApplicationName("Olimpiade Online")
        self.app.setApplicationVersion("1.1") 
        
        # Inisialisasi database
        self.db = Database() 
        
        # Session user
        self.current_user = None
        
        # Master window - satu window untuk semua
        self.master_window = QMainWindow()
        self.master_window.setWindowTitle("Olimpiade Online")
        self.master_window.resize(1000, 700)
        
        self.master_stack = QStackedWidget()
        self.master_window.setCentralWidget(self.master_stack)
        
        # Login window
        self.login_window = None
        self.main_container = None
        self.admin_window = None
    
    def run(self):
        """Jalankan aplikasi"""
        self._setup_login()
        self.master_window.showMaximized()
        sys.exit(self.app.exec())
    
    def _setup_login(self):
        """Setup login page di master window"""
        from controllers.auth_controller import LoginWindow
        self.login_window = LoginWindow(self)
        
        # Tambahkan login ke stack jika belum
        self.master_stack.addWidget(self.login_window)
        self.master_stack.setCurrentWidget(self.login_window)
        self.master_window.setWindowTitle("Login - Olimpiade Online")
    
    def show_beranda(self):
        """Setelah login berhasil, tampilkan beranda"""
        from controllers.main_container import MainContainer
        
        # Buat main container sebagai widget (bukan window terpisah)
        self.main_container = MainContainer(self)
        self.main_container.setup_pages()
        self.main_container.switch_page('beranda')
        
        # Tambahkan ke stack dan switch
        self.master_stack.addWidget(self.main_container)
        self.master_stack.setCurrentWidget(self.main_container)
        self.master_window.setWindowTitle("Beranda - Olimpiade Online")
        
        # Hapus login widget dari stack
        if self.login_window:
            self.master_stack.removeWidget(self.login_window)
            self.login_window.deleteLater()
            self.login_window = None
            
    def show_admin(self):
        """Tampilkan panel admin"""
        from controllers.admin_controller import AdminWindow
        self.admin_window = AdminWindow(self, None) # None for login_window since it's handled by app
        
        self.master_stack.addWidget(self.admin_window)
        self.master_stack.setCurrentWidget(self.admin_window)
        self.master_window.setWindowTitle("Admin Panel - Olimpiade Online")
        
        # Hapus login widget dari stack
        if self.login_window:
            self.master_stack.removeWidget(self.login_window)
            self.login_window.deleteLater()
            self.login_window = None
    
    def show_login(self):
        """Kembali ke halaman login (saat logout)"""
        # Hapus main container dari stack
        if self.main_container:
            self.master_stack.removeWidget(self.main_container)
            self.main_container.deleteLater() 
            self.main_container = None
            
        if self.admin_window:
            self.master_stack.removeWidget(self.admin_window)
            self.admin_window.deleteLater()
            self.admin_window = None
        
        # Buat login baru
        self._setup_login()
    
    def set_current_user(self, user_data):
        """Set user yang sedang login"""
        self.current_user = user_data
    
    def get_current_user(self):
        """Ambil user yang sedang login"""
        return self.current_user
    
    def logout(self):
        """Logout user"""
        self.current_user = None

if __name__ == "__main__":
    app = OlimpiadeApp()
    app.run()