from PyQt6.QtWidgets import QMainWindow, QMessageBox, QListWidgetItem, QPushButton, QHBoxLayout, QVBoxLayout, QWidget, QLabel, QGridLayout, QFrame, QMenu, QToolButton
from PyQt6.QtCore import Qt
from views.pengumuman_ui import Ui_MainWindow as PengumumanUI
from models import HasilModel

class PengumumanWindow(QMainWindow):
    def __init__(self, app, main_container):
        super().__init__()
        self.app = app
        self.main_container = main_container
        self.ui = PengumumanUI()
        self.ui.setupUi(self)
        
        # Inisialisasi model
        self.hasil_model = HasilModel()
        
        # Set window properties
        self.setWindowTitle("Pengumuman - Olimpiade Online")
        
        # Apply style for consistency
        self.apply_styles()
        
        # Setup navigation and profile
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
        self.ui.btn_pengumuman.clicked.connect(self.refresh_pengumuman)
        self.ui.btn_riwayat.clicked.connect(self.open_riwayat)
        
        # Load data awal
        self.refresh_pengumuman()
        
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
        
        self.ui.btn_pengumuman.setChecked(True)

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
    
    def load_statistik(self):
        """Load statistik medali user dengan tampilan premium"""
        user = self.app.get_current_user()
        if not user:
            return
        stat = self.hasil_model.get_statistik_medali(user[0])
        
        # stat = (emas, perak, perunggu, peserta, total)
        if stat:
            # Format text dengan ukuran font berbeda untuk angka
            self.ui.stat_emas.setText(f"<div style='margin-bottom:5px'>🥇</div><span style='font-size:18px; font-weight:bold; color:#1e293b'>{stat[0]}</span><br/><span style='color:#64748b'>Emas</span>")
            self.ui.stat_perak.setText(f"<div style='margin-bottom:5px'>🥈</div><span style='font-size:18px; font-weight:bold; color:#1e293b'>{stat[1]}</span><br/><span style='color:#64748b'>Perak</span>")
            self.ui.stat_perunggu.setText(f"<div style='margin-bottom:5px'>🥉</div><span style='font-size:18px; font-weight:bold; color:#1e293b'>{stat[2]}</span><br/><span style='color:#64748b'>Perunggu</span>")
            self.ui.stat_peserta.setText(f"<div style='margin-bottom:5px'>📜</div><span style='font-size:18px; font-weight:bold; color:#1e293b'>{stat[3]}</span><br/><span style='color:#64748b'>Peserta</span>")
            
            self.ui.stat_total.setText(f"Total Penghargaan: <b>{stat[4]}</b>")
            self.ui.stat_total.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            
            for lbl in [self.ui.stat_emas, self.ui.stat_perak, self.ui.stat_perunggu, self.ui.stat_peserta]:
                lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
                lbl.setMinimumHeight(100) # Kasih ruang lebih
                lbl.setStyleSheet("""
                    QLabel {
                        background-color: white;
                        border: 1px solid #e2e8f0;
                        border-radius: 12px;
                        padding: 15px;
                    }
                    QLabel:hover {
                        border: 2px solid #3b82f6;
                        background-color: #f8fafc;
                    }
                """)
            
            self.ui.stat_total.setStyleSheet("""
                color: #475569; 
                font-size: 14px; 
                margin-top: 10px;
                padding-right: 5px;
                border-top: 1px solid #f1f5f9;
            """)

    
    def load_hasil(self):
        """Load daftar hasil olimpiade"""
        user = self.app.get_current_user()
        if not user:
            return
        hasil_list = self.hasil_model.get_hasil_user(user[0])
        
        # Bersihkan list
        self.ui.list_hasil.clear()
        
        if not hasil_list:
            # Tampilkan pesan jika tidak ada hasil
            empty_widget = self.create_empty_widget()
            item = QListWidgetItem()
            item.setSizeHint(empty_widget.sizeHint())
            self.ui.list_hasil.addItem(item)
            self.ui.list_hasil.setItemWidget(item, empty_widget)
            return
        
        # Hitung tinggi akumulatif kartu
        total_height = 0
        
        for h in hasil_list:
            # h = (id_hasil, id_pendaftaran, id_pengguna, id_olimpiade, skor, medali, tgl_publikasi, 
            #      judul, kategori, tgl_mulai)
            
            # Buat widget item custom
            item_widget = self.create_hasil_item(h)
            
            # Buat list item
            item = QListWidgetItem()
            item.setSizeHint(item_widget.sizeHint())
            total_height += item_widget.sizeHint().height() + 10 # margin
            
            # Tambahkan ke list
            self.ui.list_hasil.addItem(item)
            self.ui.list_hasil.setItemWidget(item, item_widget)
            
        # Update tinggi list agar parent scrollarea berfungsi
        self.ui.list_hasil.setMinimumHeight(total_height + 200)
    
    def create_empty_widget(self):
        """Buat widget untuk pesan kosong"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        icon = QLabel("🏆")
        icon.setStyleSheet("font-size: 72px; color: #bdc3c7;")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(icon)
        
        text = QLabel("Belum ada pengumuman")
        text.setStyleSheet("color: #7f8c8d; font-size: 16px;")
        text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(text)
        
        btn = QLabel("Ikuti olimpiade untuk mendapatkan hasil")
        btn.setStyleSheet("color: #95a5a6; font-size: 12px;")
        btn.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(btn)
        
        return widget
    
    def create_hasil_item(self, hasil):
        """Buat widget custom untuk item hasil"""
        # hasil = (id_hasil, id_pendaftaran, id_pengguna, id_olimpiade, skor, medali, tgl_publikasi, 
        #          judul, kategori, tgl_mulai)
        
        container = QFrame()
        container.setFrameShape(QFrame.Shape.Box)
        container.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
                margin: 5px;
                padding: 10px;
            }
            QFrame:hover {
                border: 2px solid #3b82f6;
            }
        """)
        
        layout = QVBoxLayout(container)
        
        # Header: Judul dan Tanggal
        header_layout = QHBoxLayout()
        
        judul = QLabel(f"🏆 {hasil[7]}")
        judul.setStyleSheet("font-weight: bold; font-size: 14px; color: #1e293b;")
        header_layout.addWidget(judul)
        
        header_layout.addStretch()
        
        tanggal = QLabel(f"📅 {hasil[9][:10]}")
        tanggal.setStyleSheet("color: #64748b; font-size: 11px;")
        header_layout.addWidget(tanggal)
        
        layout.addLayout(header_layout)
        
        # Kategori (Tag Style)
        kat_layout = QHBoxLayout()
        kategori = QLabel(f"📚 {hasil[8]}")
        kategori.setStyleSheet("""
            QLabel {
                background-color: #f1f5f9;
                color: #64748b;
                font-size: 14px;
                padding: 3px 10px;
                border-radius: 6px;
            }
        """)
        kat_layout.addWidget(kategori)
        kat_layout.addStretch()
        layout.addLayout(kat_layout)
        
        
        # Medali dan Nilai
        medali_layout = QHBoxLayout()
        
        # Warna medali
        medali_text = ""
        medali_color = ""
        
        medali_db = str(hasil[5]).lower() if hasil[5] else ""
        
        if medali_db == 'emas':
            medali_text = "🥇 EMAS"
            medali_color = "#eab308"
        elif medali_db == 'perak':
            medali_text = "🥈 PERAK"
            medali_color = "#94a3b8"
        elif medali_db == 'perunggu':
            medali_text = "🥉 PERUNGGU"
            medali_color = "#92400e"
        else:
            medali_text = "📜 PESERTA"
            medali_color = "#3b82f6"
        
        medali_label = QLabel(medali_text)
        medali_label.setStyleSheet(f"""
            QLabel {{
                color: {medali_color};
                font-weight: bold;
                font-size: 14px;
                background-color: #f8fafc;
                border-radius: 10px;
                padding: 5px 15px;
            }}
        """)
        medali_layout.addWidget(medali_label)
        
        medali_layout.addStretch()
        
        if hasil[4]:  # skor
            skor_label = QLabel(f"Nilai: {hasil[4]}")
            skor_label.setStyleSheet("font-weight: bold; color: #1e293b;")
            medali_layout.addWidget(skor_label)
        
        layout.addLayout(medali_layout)
        
        # Konten/Catatan (Tidak ada dalam schema db)
        # if hasil[6]:  # konten
        #     konten = QLabel(hasil[6])
        #     konten.setWordWrap(True)
        #     konten.setStyleSheet("color: #475569; padding: 5px; font-size: 12px;")
        #     layout.addWidget(konten)
        
        # Tombol aksi
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        
        btn_detail = QPushButton("🗂️ DETAIL")
        btn_detail.setStyleSheet("""
            QPushButton {
                background-color: #3b82f6;
                color: white;
                border-radius: 6px;
                padding: 6px 16px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #2563eb;
            }
        """)
        btn_detail.clicked.connect(lambda: self.show_detail(hasil))
        btn_layout.addWidget(btn_detail)
        
        btn_sertifikat = QPushButton("📄 SERTIFIKAT")
        btn_sertifikat.setStyleSheet("""
            QPushButton {
                background-color: #10b981;
                color: white;
                border-radius: 6px;
                padding: 6px 16px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #059669;
            }
        """)
        btn_sertifikat.clicked.connect(lambda: self.download_sertifikat(hasil))
        btn_layout.addWidget(btn_sertifikat)
        
        layout.addLayout(btn_layout)
        
        return container
    
    def show_detail(self, hasil):
        """Tampilkan detail hasil"""
        detail_text = f"""
        <h3>Detail Hasil Olimpiade</h3>
        <p><b>Olimpiade:</b> {hasil[7]}</p>
        <p><b>Kategori:</b> {hasil[8]}</p>
        <p><b>Tanggal:</b> {hasil[9][:10]}</p>
        <p><b>Medali:</b> {hasil[5]}</p>
        <p><b>Skor:</b> {hasil[4]}</p>
        <p><b>Tanggal Publikasi:</b> {hasil[6][:10]}</p>
        <p><b>Catatan:</b> -</p>
        """
        
        QMessageBox.information(self, "Detail Hasil", detail_text)
    
    def download_sertifikat(self, hasil):
        """Download sertifikat (placeholder)"""
        QMessageBox.information(
            self, 
            "Sertifikat", 
            f"Sertifikat untuk {hasil[7]} akan segera tersedia.\n\nFitur ini dalam pengembangan."
        )
    
    def open_beranda(self):
        """Kembali ke beranda"""
        self.deselect_others(self.ui.btn_beranda)
        self.main_container.switch_page('beranda')
    
    def open_jadwal(self):
        """Kembali ke jadwal"""
        self.deselect_others(self.ui.btn_jadwal)
        self.main_container.switch_page('jadwal')
    
    def refresh_pengumuman(self):
        """Refresh halaman pengumuman"""
        self.deselect_others(self.ui.btn_pengumuman)
        self.load_statistik()
        self.load_hasil()
    
    def open_riwayat(self):
        """Beralih ke riwayat"""
        self.deselect_others(self.ui.btn_riwayat)
        self.main_container.switch_page('riwayat')

    def deselect_others(self, active_btn):
        # Mutual exclusion handled by QButtonGroup, but we force sync here
        for btn in [self.ui.btn_beranda, self.ui.btn_jadwal, self.ui.btn_pengumuman, self.ui.btn_riwayat]:
            btn.setChecked(btn == active_btn)

    def refresh_data(self):
        """Standard method for MainContainer refresh"""
        self.deselect_others(self.ui.btn_pengumuman)
        self.refresh_pengumuman()
    
    def logout(self):
        """Logout dari aplikasi"""
        reply = QMessageBox.question(
            self, 'Konfirmasi',
            'Yakin ingin logout?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.main_container.logout()