from PyQt6.QtWidgets import QMainWindow, QMessageBox, QListWidgetItem, QMenu, QPushButton, QVBoxLayout, QHBoxLayout, QWidget, QLabel, QFrame, QAbstractItemView, QToolButton
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont, QIcon
from views.beranda_ui import Ui_MainWindow as BerandaUI
from models import OlimpiadeModel, PendaftaranModel

class BerandaWindow(QMainWindow):
    def __init__(self, app, main_container):
        super().__init__()
        self.app = app
        self.main_container = main_container
        self.ui = BerandaUI()
        self.ui.setupUi(self)

        self.olimpiade_model = OlimpiadeModel()
        self.pendaftaran_model = PendaftaranModel()

        self.setWindowTitle("Beranda - Olimpiade Online")
        
        # Apply Stylesheet
        self.apply_styles()

        # Setup profile & bottom menu
        self.setup_profile_menu()
        self.setup_nav_group()

        from PyQt6.QtWidgets import QButtonGroup
        self.nav_group = QButtonGroup(self)
        self.nav_group.addButton(self.ui.beranda)
        self.nav_group.addButton(self.ui.jadwal)
        self.nav_group.addButton(self.ui.pengumuman)
        self.nav_group.addButton(self.ui.riwayat)
        self.nav_group.setExclusive(True)

        # Connect signals securely
        try: self.ui.beranda.clicked.disconnect()
        except: pass
        try: self.ui.jadwal.clicked.disconnect()
        except: pass
        try: self.ui.pengumuman.clicked.disconnect()
        except: pass
        try: self.ui.riwayat.clicked.disconnect()
        except: pass

        self.ui.beranda.clicked.connect(self.open_beranda)
        self.ui.jadwal.clicked.connect(self.open_jadwal)
        self.ui.pengumuman.clicked.connect(self.open_pengumuman)
        self.ui.riwayat.clicked.connect(self.open_riwayat)

        # Matikan fitur klik pada list (supaya cuma bisa klik tombol daftar)
        self.ui.olimpiade_1.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.ui.olimpiade_2.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.ui.olimpiade_3.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)

        # Load data awal
        self.load_olimpiade()

    def apply_styles(self):
        """Apply styles to match login page simplicity but with a premium feel"""
        # Using a clean light theme with blue accents (like common login designs)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f8fafc;
            }
            
            /* Header */
            #header_frame {
                background-color: white;
                border: none;
                border-bottom: 1px solid #e2e8f0;
            }
            #judul_app {
                color: #2563eb;
                font-size: 20px;
                font-weight: bold;
                font-family: 'Segoe UI', sans-serif;
            }
            #btn_profil {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 20px;
                padding: 0px 0px 4px 0px;
                font-size: 20px;
            }
            #btn_profil:hover {
                background-color: #1d4ed8;
            }
            
            /* Content Area */
            #scrollArea {
                background-color: transparent;
                border: none;
            }
            #scrollAreaWidgetContents {
                background-color: transparent;
            }
            #label_section {
                color: #334155;
                font-size: 16px;
                font-weight: bold;
                margin-top: 10px;
            }
            
            /* List Widget (Olimpiade Cards) */
            QListWidget {
                background-color: transparent;
                border: none;
                outline: none;
            }
            QListWidget::item {
                background-color: white;
                border-radius: 12px;
                padding: 15px;
                margin-bottom: 50px;
                color: #4b5563;
                border: 1px solid #e2e8f0;
            }
            QListWidget::item:hover {
                background-color: #f1f5f9;
                border: 1px solid #3b82f6;
            }
            QListWidget::item:selected {
                background-color: #eff6ff;
                border: 2px solid #3b82f6;
                color: #1e3a8a;
            }
            
            /* Bottom Nav Bar */
            #bottom_nav {
                background-color: white;
                border-top: 1px solid #e2e8f0;
            }
            #bottom_nav QPushButton {
                background-color: transparent;
                color: #64748b;
                border: none;
                padding: 10px;
                font-family: 'Segoe UI', sans-serif;
                font-size: 11px;
                font-weight: 500;
                border-radius: 10px;
            }
            #bottom_nav QPushButton:hover {
                background-color: #f8fafc;
                color: #2563eb;
            }
            #bottom_nav QPushButton:checked {
                color: #2563eb;
                font-weight: bold;
            }

            /* Tooltips/QMenu (Dropdown) */
            QMenu {
                background-color: white;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                padding: 5px;
                font-family: 'Segoe UI', sans-serif;
            }
            QMenu::item {
                padding: 8px 15px;
                border-radius: 5px;
            }
            QMenu::item:selected {
                background-color: #f1f5f9;
                color: #2563eb;
            }
            
            /* Scrollbar */
            QScrollBar:vertical {
                background: #f1f5f9;
                width: 6px;
                border-radius: 3px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: #cbd5e1;
                border-radius: 3px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #94a3b8;
            }
        """)

    def setup_nav_group(self):
        """Make navigation buttons behave like tabs"""
        self.ui.beranda.setCheckable(True)
        self.ui.jadwal.setCheckable(True)
        self.ui.pengumuman.setCheckable(True)
        self.ui.riwayat.setCheckable(True)
        
        # Set icons (mock for visualization)
        self.ui.beranda.setText("🏠\nBeranda")
        self.ui.jadwal.setText("📅\nJadwal")
        self.ui.pengumuman.setText("ℹ️\nInfo")
        self.ui.riwayat.setText("📋\nRiwayat")
        
        self.ui.beranda.setChecked(True)

    def setup_profile_menu(self):
        """Circular profile button with emoji only"""
        user = self.app.get_current_user()
        if user:
            # Emoji only
            self.ui.btn_profil.setText("👤")
            self.ui.btn_profil.setFixedSize(40, 40)
            self.ui.btn_profil.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
            
            menu = QMenu(self)
            
            # Use same structure as admin
            menu.addAction(f"📊 My Profile").setEnabled(False)
            menu.addSeparator()
            
            name_action = menu.addAction(f"👤 {user[3]}")
            name_action.setEnabled(False)
            
            email_action = menu.addAction(f"📧 {user[1]}")
            email_action.setEnabled(False)
            
            menu.addSeparator()
            
            logout_action = menu.addAction("🚪 Logout")
            logout_action.triggered.connect(self.logout)
            
            self.ui.btn_profil.setMenu(menu)

    def load_olimpiade(self):
        user = self.app.get_current_user()
        user_id = user[0] if user else None
        olimpiade_list = self.olimpiade_model.get_all_olimpiade(user_id)
        self.ui.olimpiade_1.clear()
        self.ui.olimpiade_2.clear()
        self.ui.olimpiade_3.clear()

        # Counter untuk menghitung tinggi maksimal konten
        counts = [0, 0, 0]
        item_height = 460 # 450 (sizehint) + 10 (spacing)

        for i, o in enumerate(olimpiade_list):
            card_widget = self.create_olimpiade_card_widget(o)
            item = QListWidgetItem()
            item.setSizeHint(QSize(100, 450))
            
            if i % 3 == 0:
                self.ui.olimpiade_1.addItem(item)
                self.ui.olimpiade_1.setItemWidget(item, card_widget)
                counts[0] += 1
            elif i % 3 == 1:
                self.ui.olimpiade_2.addItem(item)
                self.ui.olimpiade_2.setItemWidget(item, card_widget)
                counts[1] += 1
            else:
                self.ui.olimpiade_3.addItem(item)
                self.ui.olimpiade_3.setItemWidget(item, card_widget)
                counts[2] += 1

        # Set tinggi minimum agar scroll halaman (bukan per kolom)
        max_items = max(counts) if counts else 0
        total_height = max_items * item_height
        self.ui.olimpiade_1.setMinimumHeight(total_height)
        self.ui.olimpiade_2.setMinimumHeight(total_height)
        self.ui.olimpiade_3.setMinimumHeight(total_height)

    def create_olimpiade_card_widget(self, o):
        """Membuat widget kartu kustom dengan tombol daftar"""
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)

        # Judul
        judul_label = QLabel(f"🏆 <b>{o[1]}</b>")
        judul_label.setStyleSheet("font-size: 15px; color: #1e293b;")
        judul_label.setWordWrap(True)
        layout.addWidget(judul_label)

        # Separator (garis tipis)
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        line.setStyleSheet("background-color: #e2e8f0;")
        layout.addWidget(line)

        # Info Details
        details = [
            (f"📍 Kategori", o[3]),
            (f"📅 Tanggal", o[4][:16]),
            (f"🕑 Durasi", f"{o[5]} Menit"),
            # (f"👥 Kuota", f"{o[6]} Peserta")
        ]

        for icon, value in details:
            detail_label = QLabel(f"{icon}: {value}")
            detail_label.setStyleSheet("color: #64748b; font-size: 12px;")
            layout.addWidget(detail_label)

        layout.addStretch()

        # Cek apakah user sudah terdaftar
        user = self.app.get_current_user()
        is_terdaftar = False
        if user:
            is_terdaftar = self.pendaftaran_model.cek_terdaftar(user[0], o[0])

        # Tombol Daftar
        btn_daftar = QPushButton()
        
        if is_terdaftar:
            btn_daftar.setText("✅ Anda sudah mendaftar")
            btn_daftar.setEnabled(False)
            btn_daftar.setStyleSheet("""
                QPushButton {
                    background-color: #cbd5e1;
                    color: #475569;
                    border-radius: 8px;
                    padding: 10px;
                    font-weight: bold;
                    font-size: 12px;
                }
            """)
        else:
            btn_daftar.setText("🚀 Daftar Sekarang")
            btn_daftar.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_daftar.setStyleSheet("""
                QPushButton {
                    background-color: #2563eb;
                    color: white;
                    border-radius: 8px;
                    padding: 10px;
                    font-weight: bold;
                    font-size: 12px;
                }
                QPushButton:hover {
                    background-color: #1d4ed8;
                }
            """)
            
            # Simpan ID Olimpiade di tombol menggunakan property
            btn_daftar.setProperty("id_olimpiade", o[0])
            btn_daftar.setProperty("judul_olimpiade", o[1])
            btn_daftar.clicked.connect(self.proses_daftar_dari_tombol)
        
        layout.addWidget(btn_daftar)

        # Container styling
        container.setStyleSheet("""
            QWidget {
                background-color: white;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
            }
        """)
        
        # Pastikan ukuran hint cukup besar
        container.setMinimumHeight(350)
        
        return container

    def proses_daftar_dari_tombol(self):
        """Handler khusus untuk klik tombol daftar di dalam kartu"""
        btn = self.sender()
        id_olimpiade = btn.property("id_olimpiade")
        judul_olimpiade = btn.property("judul_olimpiade")
        
        user = self.app.get_current_user()
        if not user:
            QMessageBox.warning(self, "Peringatan", "Sesi berakhir. Silakan login kembali.")
            return

        # Konfirmasi
        reply = QMessageBox.question(
            self, 'Konfirmasi Pendaftaran',
            f"Daftar ke olimpiade:\n{judul_olimpiade}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            success, message = self.pendaftaran_model.daftar(user[0], id_olimpiade)
            if success:
                QMessageBox.information(self, "Berhasil", f"Selamat! {message}\nCek 'Jadwal' untuk detailnya.")
                self.load_olimpiade() # Refresh data agar status tombol berubah
            else:
                QMessageBox.warning(self, "Informasi", message)


    def open_beranda(self):
        self.load_olimpiade()
        self.deselect_others(self.ui.beranda)

    def open_jadwal(self):
        """Buka halaman jadwal olimpiade dengan countdown"""
        self.deselect_others(self.ui.jadwal)
        self.main_container.switch_page('jadwal')

    def open_pengumuman(self):
        self.deselect_others(self.ui.pengumuman)
        self.main_container.switch_page('pengumuman')

    def open_riwayat(self):
        self.deselect_others(self.ui.riwayat)
        self.main_container.switch_page('riwayat')

    def refresh_data(self):
        self.deselect_others(self.ui.beranda)
        self.load_olimpiade()

    def deselect_others(self, active_btn):
        # Handle button states
        for btn in [self.ui.beranda, self.ui.jadwal, self.ui.pengumuman, self.ui.riwayat]:
            btn.setChecked(btn == active_btn)

    def logout(self):
        reply = QMessageBox.question(
            self, 'Konfirmasi', 'Apakah Anda yakin ingin keluar?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.main_container.logout()