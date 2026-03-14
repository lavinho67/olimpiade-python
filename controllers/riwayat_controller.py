from PyQt6.QtWidgets import QMainWindow, QMessageBox, QListWidgetItem, QPushButton, QHBoxLayout, QVBoxLayout, QWidget, QLabel, QFrame, QMenu, QToolButton
from PyQt6.QtCore import Qt
from views.riwayat_ui import Ui_MainWindow as RiwayatUI
from models import RiwayatModel
import datetime

class RiwayatWindow(QMainWindow):
    def __init__(self, app, main_container):
        super().__init__()
        self.app = app
        self.main_container = main_container
        self.ui = RiwayatUI()
        self.ui.setupUi(self)

        self.riwayat_model = RiwayatModel()

        # Set window properties
        self.setWindowTitle("Riwayat - Olimpiade Online")
        
        # Apply style from Beranda for consistency
        self.apply_styles()
        
        # Setup navigation and profil
        self.setup_nav_group()
        self.setup_profile_menu()

        from PyQt6.QtWidgets import QButtonGroup
        self.nav_group = QButtonGroup(self)
        self.nav_group.addButton(self.ui.btn_beranda)
        self.nav_group.addButton(self.ui.btn_jadwal)
        self.nav_group.addButton(self.ui.btn_pengumuman)
        self.nav_group.addButton(self.ui.btn_riwayat)
        self.nav_group.setExclusive(True)

        # Connect navigation buttons safely
        try: self.ui.btn_beranda.clicked.disconnect()
        except: pass
        try: self.ui.btn_jadwal.clicked.disconnect()
        except: pass
        try: self.ui.btn_pengumuman.clicked.disconnect()
        except: pass
        try: self.ui.btn_riwayat.clicked.disconnect()
        except: pass

        self.ui.btn_beranda.clicked.connect(self.open_beranda)
        self.ui.btn_jadwal.clicked.connect(self.open_jadwal)
        self.ui.btn_pengumuman.clicked.connect(self.open_pengumuman)
        self.ui.btn_riwayat.clicked.connect(self.refresh_riwayat)
        
        # Load data awal
        self.load_riwayat()
        
    def apply_styles(self):
        """Standardize across all windows"""
        self.setStyleSheet("""
            QMainWindow { background-color: #f8fafc; }
            #header_frame { background-color: white; border-bottom: 1px solid #e2e8f0; }
            #judul_app { color: #2563eb; }
            #btn_profil {
                background-color: #2563eb; color: white;
                border: none; border-radius: 20px;
                padding: 0px 0px 4px 0px; 
                font-size: 20px;
            }
            #btn_profil:hover {
                background-color: #1d4ed8;
            }
            #bottom_nav { background-color: white; border-top: 1px solid #e2e8f0; }
            #bottom_nav QPushButton {
                background-color: transparent; color: #64748b;
                border: none; padding: 10px; font-family: 'Segoe UI'; font-size: 11px;
                font-weight: 500; border-radius: 10px;
            }
            #bottom_nav QPushButton:hover {
                background-color: #f8fafc;
                color: #2563eb;
            }
            #bottom_nav QPushButton:checked { color: #2563eb; font-weight: bold; }
            QListWidget { background-color: transparent; border: none; }
            QMenu { background-color: white; border: 1px solid #e2e8f0; border-radius: 8px; padding: 5px; }
            QMenu::item { padding: 8px 15px; border-radius: 5px; }
            QMenu::item:selected { background-color: #f1f5f9; color: #2563eb; }
        """)

    def setup_nav_group(self):
        """Standardize bottom navigation"""
        self.ui.btn_beranda.setCheckable(True)
        self.ui.btn_jadwal.setCheckable(True)
        self.ui.btn_pengumuman.setCheckable(True)
        self.ui.btn_riwayat.setCheckable(True)
        
        self.ui.btn_beranda.setText("🏠\nBeranda")
        self.ui.btn_jadwal.setText("📅\nJadwal")
        self.ui.btn_pengumuman.setText("ℹ️\nInfo")
        self.ui.btn_riwayat.setText("📋\nRiwayat")
        
        self.ui.btn_riwayat.setChecked(True)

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

    def load_riwayat(self):
        """load data riwayat"""
        user = self.app.get_current_user()
        if not user:
            return
        riwayat_list = self.riwayat_model.get_riwayat_user(user[0])

        self.ui.list_riwayat.clear()

        if not riwayat_list:
            empty_widget = self.create_empty_widget()
            item = QListWidgetItem()
            item.setSizeHint(empty_widget.sizeHint())
            self.ui.list_riwayat.addItem(item)
            self.ui.list_riwayat.setItemWidget(item, empty_widget)
            return

        # Hitung tinggi akumulatif kartu
        total_height = 0
        
        for r in riwayat_list:
            item_widget = self.create_riwayat_item(r)

            item = QListWidgetItem()
            item.setSizeHint(item_widget.sizeHint())
            total_height += item_widget.sizeHint().height() + 10 # margin

            self.ui.list_riwayat.addItem(item)
            self.ui.list_riwayat.setItemWidget(item, item_widget) 
            
        # Update tinggi list agar parent scrollarea berfungsi
        self.ui.list_riwayat.setMinimumHeight(total_height + 200)
    def create_empty_widget(self):
        """buat widget costum"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        icon = QLabel("📜")
        icon.setStyleSheet("font-size: 100px; color: #9ca3af;")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(icon)

        text = QLabel("Belum ada riwayat")
        text.setStyleSheet("font-size: 16px; color: #1e293b;")
        text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(text)

        btn = QLabel("Ikuti Olimpiade")
        btn.setStyleSheet("font-size: 16px; color: #1e293b;")
        btn.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(btn) 

        return widget

    def create_riwayat_item(self, riwayat):
        """buat widget costum"""
        container = QFrame()
        container.setFrameShape(QFrame.Shape.Box)
        container.setStyleSheet("""
        QFrame {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
                margin: 5px;
                padding: 10px;
                }
        QFrame:hover {
                border: 2px solid #e0e0e0;
                }
            """)

        layout = QVBoxLayout(container)

        header_layout = QHBoxLayout()
        judul_label = QLabel(f"<b>🏆 {riwayat[4]}</b>")
        judul_label.setStyleSheet("font-size: 14px; color: #1e293b;")
        header_layout.addWidget(judul_label)

        header_layout.addStretch()

        status_label = QLabel(f"{riwayat[1].lower()}")
        status_label.setStyleSheet("""
            QLabel{
                font-size: 14px;
                color: #1e293b;
                background-color: #f1f5f9;
                border-radius: 8px;
                padding: 5px;
                font-weight: bold;
            }
        """)

        header_layout.addWidget(status_label)

        layout.addLayout(header_layout)

        info1_layout = QHBoxLayout()
        tanggal = QLabel(f"📅 {riwayat[6][:10]}")
        tanggal.setStyleSheet("font-size: 14px; color: #1e293b;")
        info1_layout.addWidget(tanggal)

        info1_layout.addStretch()

        kategori = QLabel(f"{riwayat[5]}")
        kategori.setStyleSheet("font-size: 14px; color: #1e293b;")
        info1_layout.addWidget(kategori)

        layout.addLayout(info1_layout)

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        line.setStyleSheet("background-color: #e0e0e0; max-height: 1px;")
        layout.addWidget(line)       

        if riwayat [8] : 
            hasil_layout = QHBoxLayout()

            medali_text = ""
            medali_color = ""   

            medali_db = str(riwayat[8]).lower() if riwayat[8] else ""
            
            if medali_db == "emas":
                medali_text = "🥇 EMAS"
                medali_color = "#eab308"
            elif medali_db == "perak":
                medali_text = "🥈 PERAK"
                medali_color = "#94a3b8"
            elif medali_db == "perunggu":
                medali_text = "🥉 PERUNGGU"
                medali_color = "#92400e"
            else:
                medali_text = "📜 PESERTA"
                medali_color = "#3b82f6"

            medali_label = QLabel(medali_text)
            medali_label.setStyleSheet(f"""
            QLabel {{
                color: {medali_color};
                font-size: 14px;
                font-weight: bold;
            }}
            """)
            hasil_layout.addWidget(medali_label)

            hasil_layout.addStretch()

            if riwayat[9] is not None:
                skor_label = QLabel(f"Nilai: {riwayat[9]}")
                skor_label.setStyleSheet("font-size: 14px; color: #1e293b;")
                hasil_layout.addWidget(skor_label)

            layout.addLayout(hasil_layout)

            info_label = QLabel("Sertifikat telah ada")
            info_label.setStyleSheet("font-size: 14px; color: #1e293b;")
            layout.addWidget(info_label)

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        btn_sertifikat = QPushButton("Unduh Sertifikat")
        btn_sertifikat.setStyleSheet("""
            QPushButton {
                background-color: #f1f5f9;
                border: 1px solid #e2e8f0;
                border-radius: 20px;
                padding: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #e2e8f0;
            }
        """)
        btn_sertifikat.clicked.connect(lambda: self.unduh_sertifikat(riwayat))
        btn_layout.addWidget(btn_sertifikat)

        layout.addLayout(btn_layout)

        return container

    def unduh_sertifikat(self, riwayat):
        """unduh/lihat sertifikat"""
        medali = riwayat[8] or "peserta"
        
        QMessageBox.information(
            self,
            "Sertifikat",
            f"""
            <h3>Sertifikat Olimpiade</h3>
            <p><b>Olimpiade:</b> {riwayat[4]}</p>
            <p><b>Kategori:</b> {riwayat[5]}</p>
            <p><b>Tanggal:</b> {riwayat[6][:10]}</p>
            <p><b>Pencapaian:</b> {medali}</p>
            <p><b>Nilai:</b> {riwayat[9] or '-'}</p>
            <br>
            <p><i>Fitur download sertifikat PDF akan segera hadir!</i></p>
            """
        )

    def open_beranda(self):
        """kembali ke beranda"""
        self.deselect_others(self.ui.btn_beranda)
        self.main_container.switch_page('beranda')

    def open_jadwal(self):
        """buka jadwal"""
        self.deselect_others(self.ui.btn_jadwal)
        self.main_container.switch_page('jadwal')

    def open_pengumuman(self):
        """buka pengumuman"""
        self.deselect_others(self.ui.btn_pengumuman)
        self.main_container.switch_page('pengumuman')
    
    def refresh_riwayat(self):
        """refresh riwayat"""
        self.deselect_others(self.ui.btn_riwayat)
        self.load_riwayat()

    def deselect_others(self, active_btn):
        # Mutual exclusion handled by QButtonGroup, but we force sync here
        for btn in [self.ui.btn_beranda, self.ui.btn_jadwal, self.ui.btn_pengumuman, self.ui.btn_riwayat]:
            btn.setChecked(btn == active_btn)

    def refresh_data(self):
        self.deselect_others(self.ui.btn_riwayat)
        self.load_riwayat()

    def logout(self):
        """logout"""
        reply = QMessageBox.question(
            self,
            "Logout",
            "Yakin ingin logout?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.main_container.logout()