from PyQt6.QtWidgets import QMainWindow, QMessageBox, QListWidgetItem, QPushButton, QHBoxLayout, QWidget, QVBoxLayout, QLabel, QMenu, QToolButton
from PyQt6.QtCore import Qt, QTimer, QSize
from views.jadwal_ui import Ui_MainWindow as JadwalUI
from models import PendaftaranModel
from utils.time_utils import hitung_sisa_waktu

class JadwalWindow(QMainWindow):
    def __init__(self, app, main_container):
        super().__init__()
        self.app = app
        self.main_container = main_container
        self.ui = JadwalUI()
        self.ui.setupUi(self)
        
        # Inisialisasi model
        self.pendaftaran_model = PendaftaranModel()
        
        # Set window properties
        self.setWindowTitle("Jadwal - Olimpiade Online")
        
        # Apply style from Beranda for consistency
        self.apply_styles()
        
        # Setup profil & bottom menu
        self.setup_profile_menu()
        self.setup_nav_group()
        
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
        self.ui.btn_jadwal.clicked.connect(self.refresh_jadwal)
        self.ui.btn_pengumuman.clicked.connect(self.open_pengumuman)
        self.ui.btn_riwayat.clicked.connect(self.open_riwayat)
        
        # Timer untuk update countdown setiap detik agar terlihat detiknya berjalan
        self.timer = QTimer()
        self.timer.timeout.connect(self.load_jadwal)
        self.timer.start(1000)  # Update setiap 1 detik
        
        # Load data awal
        self.load_jadwal()

    def apply_styles(self):
        """Standardize across all landscape windows"""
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
        """Standardize bottom navigation with other windows"""
        self.ui.btn_beranda.setCheckable(True)
        self.ui.btn_jadwal.setCheckable(True)
        self.ui.btn_pengumuman.setCheckable(True)
        self.ui.btn_riwayat.setCheckable(True)
        
        self.ui.btn_beranda.setText("🏠\nBeranda")
        self.ui.btn_jadwal.setText("📅\nJadwal")
        self.ui.btn_pengumuman.setText("ℹ️\nInfo")
        self.ui.btn_riwayat.setText("📋\nRiwayat")
        
        self.ui.btn_jadwal.setChecked(True)
        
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
    
    def load_jadwal(self):
        """Load jadwal olimpiade yang akan diikuti"""
        user = self.app.get_current_user()
        if not user:
            return
        jadwal_list = self.pendaftaran_model.get_jadwal_user(user[0])
        
        # Bersihkan list
        self.ui.list_jadwal.clear()
        
        if not jadwal_list:
            # Tampilkan pesan jika tidak ada jadwal
            self.ui.list_jadwal.setMinimumHeight(200)
            empty_item = QListWidgetItem("📭 Belum ada jadwal pendaftaran.")
            empty_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            empty_item.setForeground(Qt.GlobalColor.gray)
            self.ui.list_jadwal.addItem(empty_item)
            return
        
        # Hitung tinggi akumulatif kartu
        total_height = 0
        
        for j in jadwal_list:
            # j = (id_pendaftaran, id_pengguna, id_olimpiade, status, tgl_daftar, 
            #      judul, kategori, tgl_mulai, durasi)
            
            # Hitung sisa waktu (sekarang menyertakan durasi)
            sisa_waktu = hitung_sisa_waktu(j[7], j[8])
            
            # Format tanggal
            tgl_mulai = j[7][:10]
            jam_mulai = j[7][11:16]
            
            # Buat widget item custom
            item_widget = self.create_jadwal_item(
                id_pendaftaran=j[0],
                judul=j[5],
                kategori=j[6],
                tanggal=tgl_mulai,
                jam=jam_mulai,
                durasi=j[8],
                sisa_waktu=sisa_waktu
            )
            
            # Buat list item
            item = QListWidgetItem()
            item.setSizeHint(item_widget.sizeHint())
            total_height += item_widget.sizeHint().height() + 10 # 10 is spacing/margin
            
            # Tambahkan ke list
            self.ui.list_jadwal.addItem(item)
            self.ui.list_jadwal.setItemWidget(item, item_widget)
            
        # Update tinggi list agar parent scrollarea berfungsi
        self.ui.list_jadwal.setMinimumHeight(total_height + 200)
    
    def create_jadwal_item(self, id_pendaftaran, judul, kategori, tanggal, jam, durasi, sisa_waktu):
        """Membuat widget custom untuk item jadwal yang indah"""
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(20, 15, 20, 15)
        
        # Baris Header (Judul & Kategori)
        header_layout = QHBoxLayout()
        judul_label = QLabel(f"<b>🏆 {judul}</b>")
        judul_label.setStyleSheet("font-size: 16px; color: #1e293b;")
        header_layout.addWidget(judul_label)
        
        kategori_badge = QLabel(f" {kategori} ")
        kategori_badge.setStyleSheet("""
            background-color: #eff6ff;
            color: #2563eb;
            border-radius: 4px;
            padding: 2px 8px;
            font-size: 11px;
            font-weight: bold;
        """)
        header_layout.addStretch()
        header_layout.addWidget(kategori_badge)
        layout.addLayout(header_layout)
        
        # Baris Info Detail
        info_layout = QHBoxLayout()
        info_layout.setSpacing(15)
        
        lbl_tanggal = QLabel(f"📅 {tanggal}")
        lbl_tanggal.setStyleSheet("color: #64748b; font-size: 13px;")
        info_layout.addWidget(lbl_tanggal)
        
        lbl_jam = QLabel(f"⏰ {jam} WIB")
        lbl_jam.setStyleSheet("color: #64748b; font-size: 13px;")
        info_layout.addWidget(lbl_jam)
        
        lbl_durasi = QLabel(f"⏱️ {durasi} menit")
        lbl_durasi.setStyleSheet("color: #64748b; font-size: 13px;")
        info_layout.addWidget(lbl_durasi)
        
        info_layout.addStretch()
        layout.addLayout(info_layout)
        
        # Baris Countdown & Tombol
        bottom_layout = QHBoxLayout()
        
        # Penanganan format teks status dari hitung_sisa_waktu
        sisa_label = QLabel(sisa_waktu)
        
        # Styling sisa_label berdasarkan status
        if "selesai" in sisa_waktu.lower():
            sisa_label.setStyleSheet("color: #64748b; font-size: 13px; font-weight: bold;")
        elif "sedang berlangsung" in sisa_waktu.lower():
            sisa_label.setStyleSheet("color: #2563eb; font-size: 13px; font-weight: bold;")
        else:
            sisa_label.setStyleSheet("color: #dc2626; font-size: 13px;")
        
        bottom_layout.addWidget(sisa_label)
        bottom_layout.addStretch()
        
        btn_mulai = QPushButton("🚀 MULAI UJIAN")
        btn_mulai.setMinimumWidth(120)
        btn_mulai.setStyleSheet("""
            QPushButton {
                background-color: #2563eb; color: white; border-radius: 8px;
                padding: 10px 18px; font-weight: bold; font-size: 12px;
            }
            QPushButton:hover { background-color: #1d4ed8; }
            QPushButton:disabled { background-color: #cbd5e1; color: #94a3b8; }
        """)
        
        # Logika Aktifkan Tombol: Harus benar-benar sudah masuk waktu ujian
        # Cek sisa_waktu yang dikirim dari time_utils
        is_ready = "sedang berlangsung" in sisa_waktu.lower()
        is_finished = "selesai" in sisa_waktu.lower()
        
        if is_ready:
            btn_mulai.clicked.connect(lambda: self.mulai_ujian(id_pendaftaran))
            btn_mulai.setEnabled(True)
        elif is_finished:
            btn_mulai.setEnabled(False)
            btn_mulai.setText("🏁 SELESAI")
            btn_mulai.setStyleSheet("""
                QPushButton {
                    background-color: #f1f5f9; color: #94a3b8; border-radius: 8px;
                    padding: 10px 18px; font-weight: bold; font-size: 12px;
                }
            """)
        else:
            btn_mulai.setEnabled(False)
            btn_mulai.setText("🔒 BELUM DIBUKA")
        
        bottom_layout.addWidget(btn_mulai)
        layout.addLayout(bottom_layout)
        
        # Style utama container
        container.setStyleSheet("""
            QWidget {
                background-color: white; border: 1px solid #e2e8f0;
                border-radius: 12px; margin: 4px;
            }
            QWidget:hover { border: 2px solid #3b82f6; }
        """)
        
        return container
    
    def mulai_ujian(self, id_pendaftaran):
        """Memulai ujian"""
        self.main_container.open_ujian(id_pendaftaran)
    
    def open_beranda(self):
        """Kembali ke beranda"""
        self.deselect_others(self.ui.btn_beranda)
        self.main_container.switch_page('beranda')

    def refresh_jadwal(self):
        self.deselect_others(self.ui.btn_jadwal)
        self.load_jadwal()
    
    def open_pengumuman(self):
        """buka halaman pengumuman"""
        self.deselect_others(self.ui.btn_pengumuman)
        self.main_container.switch_page('pengumuman')
    
    def open_riwayat(self):
        self.deselect_others(self.ui.btn_riwayat)
        self.main_container.switch_page('riwayat')

    def deselect_others(self, active_btn):
        # Mutual exclusion handled by QButtonGroup, but we force sync here
        for btn in [self.ui.btn_beranda, self.ui.btn_jadwal, self.ui.btn_pengumuman, self.ui.btn_riwayat]:
            btn.setChecked(btn == active_btn)

    def refresh_data(self):
        self.deselect_others(self.ui.btn_jadwal)
        self.load_jadwal()
    
    def logout(self):
        reply = QMessageBox.question(
            self, 'Konfirmasi', 'Keluar dari aplikasi?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.main_container.logout()
    
    def closeEvent(self, event):
        self.timer.stop()
        event.accept()