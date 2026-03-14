import sys
from PyQt6.QtWidgets import QMainWindow, QMessageBox, QApplication
from PyQt6.QtCore import Qt
from views.login_ui import Ui_MainWindow as LoginUI
from views.register_ui import Ui_MainWindow as RegisterUI
from models import UserModel

class LoginWindow(QMainWindow):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.ui = LoginUI()
        self.ui.setupUi(self)
        self.user_model = UserModel()
        
        # Set window properties
        self.setWindowTitle("Login - Olimpiade Online")
        
        # Connect buttons
        self.ui.btn_login.clicked.connect(self.handle_login)
        self.ui.btn_register.clicked.connect(self.open_register)
        
        # Set cursor to pointing hand for register link
        self.ui.btn_register.setCursor(Qt.CursorShape.PointingHandCursor)

        # Apply cohesive styling
        self.apply_styles()

    def apply_styles(self):
        """Cohesive styling with Beranda (Clean Light Theme)"""
        self.setStyleSheet("""
            QMainWindow { background-color: #f8fafc; }
            #container {
                background-color: white;
                border: 1px solid #e2e8f0;
                border-radius: 15px;
            }
            QLabel#label { color: #2563eb; }
            QLabel { color: #64748b; font-size: 13px; font-weight: 500; font-family: 'Segoe UI'; }
            QLineEdit {
                background-color: white; border: 1px solid #e2e8f0; border-radius: 8px;
                padding: 10px 15px; font-size: 14px; color: #1e293b;
            }
            QLineEdit:focus { border: 2px solid #3b82f6; }
            QPushButton#btn_login {
                background-color: #2563eb; color: white; border: none; border-radius: 8px;
                font-family: 'Segoe UI'; font-size: 15px; font-weight: bold;
            }
            QPushButton#btn_login:hover { background-color: #1d4ed8; }
            QPushButton#btn_register {
                background-color: transparent;
                color: #2563eb;
                border: none;
                font-size: 13px;
                font-weight: 600;
                text-decoration: underline;
                padding: 0px;
            }
            QPushButton#btn_register:hover {
                color: #1d4ed8;
            }
        """)

    def handle_login(self):
        email = self.ui.email_input.text().strip()
        password = self.ui.password_input.text()

        if not email or not password:
            QMessageBox.warning(self, "Peringatan", "Email dan password harus diisi!")
            return
        
        if self.check_admin_login(email, password):
            self.app.show_admin()
            return
        
        success, result = self.user_model.login(email, password)

        if success:
            self.app.set_current_user(result)
            QMessageBox.information(self, "Sukses", f"Selamat Datang {result[3]}!")
            self.open_beranda()
        else:
            QMessageBox.critical(self, "Error", result)

    def open_register(self):
        self.register_window = RegisterWindow(self.app, self)
        # Gunakan master stack untuk transisi mulus
        master_stack = self.app.master_stack
        master_stack.addWidget(self.register_window)
        master_stack.setCurrentWidget(self.register_window)
        self.app.master_window.setWindowTitle("Register - Olimpiade Online")

    def open_beranda(self):
        self.app.show_beranda()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Return or event.key() == Qt.Key.Key_Enter:
            self.handle_login()

    def check_admin_login(self, email, password):
        """cek apakah login sebagai admin"""
        if email == "admin@olimpiade.com" and password == "admin123":
            return True
        return False

class RegisterWindow(QMainWindow):
    def __init__(self, app, login_window):
        super().__init__()
        self.app = app
        self.login_window = login_window
        self.ui = RegisterUI()
        self.ui.setupUi(self)
        self.user_model = UserModel()
        
        self.setWindowTitle("Register - Olimpiade Online")
        
        # Connect buttons
        self.ui.btn_register.clicked.connect(self.handle_register)
        self.ui.btn_back.clicked.connect(self.back_to_login)

        # Set cursor to pointing hand for back link
        self.ui.btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        
        self.apply_styles()

    def apply_styles(self):
        self.setStyleSheet("""
            QMainWindow { background-color: #f8fafc; }
            #container {
                background-color: white; border: 1px solid #e2e8f0; border-radius: 15px;
            }
            QLabel#judul { color: #2563eb; }
            QLabel { color: #64748b; font-size: 13px; font-weight: 500; font-family: 'Segoe UI'; }
            QLineEdit {
                background-color: white; border: 1px solid #e2e8f0; border-radius: 8px;
                padding: 10px 15px; font-size: 13px; color: #1e293b;
            }
            QLineEdit:focus { border: 2px solid #3b82f6; }
            QPushButton#btn_register {
                background-color: #2563eb; color: white; border: none; border-radius: 8px;
                font-family: 'Segoe UI'; font-size: 14px; font-weight: bold;
            }
            QPushButton#btn_register:hover { background-color: #1d4ed8; }
            QPushButton#btn_back {
                background-color: transparent;
                color: #2563eb;
                border: none;
                font-size: 13px;
                font-weight: 600;
                text-decoration: underline;
                padding: 0px;
                margin-top: 5px;
            }
            QPushButton#btn_back:hover {
                color: #1d4ed8;
            }
        """)

    def handle_register(self):
        nama = self.ui.nama_input.text().strip()
        email = self.ui.email_input.text().strip()
        password = self.ui.password_input.text()
        sekolah = self.ui.sekolah_input.text().strip()
        if not all([nama, email, password, sekolah]):
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return
        success, message = self.user_model.register(email, password, nama, sekolah)
        if success:
            QMessageBox.information(self, "Sukses", message)
            self.back_to_login()
        else:
            QMessageBox.critical(self, "Error", message)

    def back_to_login(self):
        # Kembali ke login melalui master stack
        master_stack = self.app.master_stack
        # Buat login baru
        self.app._setup_login()
        # Hapus register dari stack
        master_stack.removeWidget(self)
        self.deleteLater()