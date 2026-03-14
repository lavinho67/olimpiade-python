from PyQt6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QMenu, QFileDialog, QHeaderView, QVBoxLayout
from PyQt6.QtCore import Qt
from views.admin_ui import Ui_MainWindow as AdminUI
from models.admin_model import AdminModel
import sqlite3
from datetime import datetime, timedelta
from PyQt6.QtGui import QColor

class AdminWindow(QWidget):
    def __init__(self, app, login_window):
        super().__init__()
        self.app = app
        self.login_window = login_window
        self.ui = AdminUI()
        self.ui.setupUi(self)

    def setCentralWidget(self, widget):
        """Mock method for QMainWindow compatibility in UI files"""
        if self.layout():
            while self.layout().count():
                child = self.layout().takeAt(0)
                if child.widget():
                    child.widget().deleteLater()
        else:
            layout = QVBoxLayout(self)
            layout.setContentsMargins(0, 0, 0, 0)
            self.setLayout(layout)
        
        self.layout().addWidget(widget)
        
        # Inisialisasi model
        self.model = AdminModel()
        
        # Setup tampilan
        self.setWindowTitle("Admin Panel - Olimpiade Online")
        self.setup_kategori_combo()
        self.setup_jawaban_combo()
        self.setup_profile_menu()
        
        # Connect buttons
        self.ui.btn_tambah_olimpiade.clicked.connect(self.tambah_olimpiade)
        self.ui.btn_tambah_soal.clicked.connect(self.tambah_soal)
        self.ui.btn_import_excel.clicked.connect(self.import_excel)
        
        # Connect combobox
        self.ui.combo_pilih_olimpiade.currentIndexChanged.connect(self.load_soal)
        
        # Load data awal
        self.load_olimpiade()
        self.load_pilihan_olimpiade()
        self.update_statistik()
        
        # Timer untuk auto-refresh status setiap 30 detik
        from PyQt6.QtCore import QTimer
        self.status_timer = QTimer()
        self.status_timer.timeout.connect(self.load_olimpiade)
        self.status_timer.start(30000)  # 30 detik
    
    def setup_kategori_combo(self):
        """Setup combobox kategori olimpiade"""
        self.ui.combo_kategori.addItems([
            "Matematika", "Fisika", "Kimia", "Biologi", "Informatika"
        ])
    
    def setup_jawaban_combo(self):
        """Setup combobox jawaban benar"""
        self.ui.combo_jawaban.addItems(["A", "B", "C", "D"])
    
    def setup_profile_menu(self):
        """Standardized circular profile button for Admin"""
        # Emoji only
        self.ui.btn_profile.setText("👤")
        self.ui.btn_profile.setFixedSize(40, 40)
        
        # Set instant menu for QPushButton
        self.ui.btn_profile.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 20px;
                padding: 0px 0px 4px 0px;
                text-align: center;
                font-size: 20px;
            }
            QPushButton:hover {
                background-color: #2980b9;
                border: 1px solid #ffffff;
            }
            QPushButton::menu-indicator { image: none; }
        """)
        
        menu = QMenu(self)
        
        # Info admin
        menu.addAction(f"👤 Admin Panel").setEnabled(False)
        menu.addSeparator()
        
        # Logout
        logout_action = menu.addAction("🚪 Logout")
        logout_action.triggered.connect(self.logout)
        
        self.ui.btn_profile.setMenu(menu)
    
    def load_olimpiade(self):
        """Load daftar olimpiade ke tabel"""
        olimpiade = self.model.get_all_olimpiade()
        
        self.ui.table_olimpiade.setRowCount(len(olimpiade))
        self.ui.table_olimpiade.setColumnCount(8)
        self.ui.table_olimpiade.setHorizontalHeaderLabels(
            ["ID", "Judul", "Kategori", "Tanggal Mulai", "Durasi", "Kuota", "Status", "Aksi"]
        )
        
        for row, o in enumerate(olimpiade):
            # Isi data dasar
            for col, val in enumerate(o):
                self.ui.table_olimpiade.setItem(row, col, QTableWidgetItem(str(val)))
            
            # Hitung Status
            # o = (id, judul, kategori, tgl_mulai, durasi, kuota)
            try:
                tgl_mulai = datetime.strptime(o[3], '%Y-%m-%d %H:%M')
                durasi = int(o[4])
                now = datetime.now()
                tgl_selesai = tgl_mulai + timedelta(minutes=durasi)
                
                if now < tgl_mulai:
                    status_text = "⏳ Belum dimulai"
                    status_color = "#64748b"
                elif now > tgl_selesai:
                    status_text = "✅ Selesai"
                    status_color = "#ef4444"
                else:
                    status_text = "🟢 Berlangsung"
                    status_color = "#22c55e"
                
                status_item = QTableWidgetItem(status_text)
                status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                status_item.setForeground(QColor(status_color))
                self.ui.table_olimpiade.setItem(row, 6, status_item)
                
            except Exception as e:
                print(f"Error hitung status: {e}")
                self.ui.table_olimpiade.setItem(row, 6, QTableWidgetItem("-"))
            
            # Tombol hapus
            btn_hapus = self.create_delete_button(o[0], "olimpiade")
            self.ui.table_olimpiade.setCellWidget(row, 7, btn_hapus)
        
        # Atur lebar kolom
        self.ui.table_olimpiade.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self.ui.table_olimpiade.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
    
    def load_pilihan_olimpiade(self):
        """Load pilihan olimpiade ke combobox"""
        self.ui.combo_pilih_olimpiade.clear()
        
        olimpiade = self.model.get_all_olimpiade()
        
        for o in olimpiade:
            id_olimpiade, judul = o[0], o[1]
            self.ui.combo_pilih_olimpiade.addItem(f"{judul}", id_olimpiade)
    
    def load_soal(self):
        """Load daftar soal untuk olimpiade yang dipilih"""
        id_olimpiade = self.ui.combo_pilih_olimpiade.currentData()
        if not id_olimpiade:
            return
        
        soal = self.model.get_soal_by_olimpiade(id_olimpiade)
        
        self.ui.table_soal.setRowCount(len(soal))
        self.ui.table_soal.setColumnCount(9)
        self.ui.table_soal.setHorizontalHeaderLabels(
            ["ID", "No", "Soal", "A", "B", "C", "D", "Jawaban", "Aksi"]
        )
        
        for row, s in enumerate(soal):
            # ID
            self.ui.table_soal.setItem(row, 0, QTableWidgetItem(str(s[0])))
            # Nomor
            self.ui.table_soal.setItem(row, 1, QTableWidgetItem(str(s[1])))
            # Soal (potong jika terlalu panjang)
            soal_text = s[2][:50] + "..." if len(s[2]) > 50 else s[2]
            self.ui.table_soal.setItem(row, 2, QTableWidgetItem(soal_text))
            # Pilihan
            self.ui.table_soal.setItem(row, 3, QTableWidgetItem(s[3]))
            self.ui.table_soal.setItem(row, 4, QTableWidgetItem(s[4]))
            self.ui.table_soal.setItem(row, 5, QTableWidgetItem(s[5]))
            self.ui.table_soal.setItem(row, 6, QTableWidgetItem(s[6]))
            # Jawaban
            self.ui.table_soal.setItem(row, 7, QTableWidgetItem(s[7]))
            
            # Tombol hapus
            btn_hapus = self.create_delete_button(s[0], "soal")
            self.ui.table_soal.setCellWidget(row, 8, btn_hapus)
        
        # Update info jumlah soal
        self.update_jumlah_soal(len(soal))
    
    def update_jumlah_soal(self, jumlah):
        """Update label jumlah soal"""
        self.ui.label_jumlah_soal.setText(f"Total: {jumlah} Soal")
    
    def create_delete_button(self, id_item, tipe):
        """Buat tombol hapus dengan style"""
        from PyQt6.QtWidgets import QPushButton
        
        btn = QPushButton("🗑️ Hapus")
        btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border-radius: 3px;
                padding: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        
        if tipe == "olimpiade":
            btn.clicked.connect(lambda checked, id=id_item: self.hapus_olimpiade(id))
        else:
            btn.clicked.connect(lambda checked, id=id_item: self.hapus_soal(id))
        
        return btn
    
    def tambah_olimpiade(self):
        """Tambah olimpiade baru"""
        judul = self.ui.input_judul.text().strip()
        kategori = self.ui.combo_kategori.currentText()
        tanggal = self.ui.input_tanggal.text().strip()
        durasi = self.ui.input_durasi.text().strip()
        kuota = self.ui.input_kuota.text().strip()
        
        if not judul or not tanggal or not durasi or not kuota:
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return
        
        try:
            durasi = int(durasi)
            kuota = int(kuota)
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Durasi dan Kuota harus angka!")
            return
        
        try:
            self.model.tambah_olimpiade(judul, kategori, tanggal, durasi, kuota)
            QMessageBox.information(self, "Sukses", "Olimpiade berhasil ditambahkan!")
            
            # Clear form
            self.ui.input_judul.clear()
            self.ui.input_tanggal.clear()
            self.ui.input_durasi.clear()
            self.ui.input_kuota.clear()
            
            # Reload data
            self.load_olimpiade()
            self.load_pilihan_olimpiade()
            self.update_statistik()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menambah olimpiade: {str(e)}")
    
    def hapus_olimpiade(self, id_olimpiade):
        """Hapus olimpiade"""
        reply = QMessageBox.question(
            self, 
            "Konfirmasi", 
            "Yakin ingin menghapus olimpiade ini?\nSemua soal terkait akan ikut terhapus!",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.model.hapus_olimpiade(id_olimpiade)
            QMessageBox.information(self, "Sukses", "Olimpiade berhasil dihapus!")
            
            # Reload data
            self.load_olimpiade()
            self.load_pilihan_olimpiade()
            self.update_statistik()
    
    def tambah_soal(self):
        """Tambah soal baru"""
        id_olimpiade = self.ui.combo_pilih_olimpiade.currentData()
        if not id_olimpiade:
            QMessageBox.warning(self, "Peringatan", "Pilih olimpiade terlebih dahulu!")
            return
        
        soal = self.ui.input_soal.toPlainText().strip()
        a = self.ui.input_pilihan_a.text().strip()
        b = self.ui.input_pilihan_b.text().strip()
        c = self.ui.input_pilihan_c.text().strip()
        d = self.ui.input_pilihan_d.text().strip()
        jawaban = self.ui.combo_jawaban.currentText()
        
        if not soal or not a or not b or not c or not d:
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return
        
        try:
            nomor = self.model.tambah_soal(id_olimpiade, soal, a, b, c, d, jawaban)
            QMessageBox.information(self, "Sukses", f"Soal nomor {nomor} berhasil ditambahkan!")
            
            # Clear form
            self.ui.input_soal.clear()
            self.ui.input_pilihan_a.clear()
            self.ui.input_pilihan_b.clear()
            self.ui.input_pilihan_c.clear()
            self.ui.input_pilihan_d.clear()
            
            # Reload data
            self.load_soal()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menambah soal: {str(e)}")
    
    def hapus_soal(self, id_soal):
        """Hapus soal"""
        reply = QMessageBox.question(
            self, 
            "Konfirmasi", 
            "Yakin ingin menghapus soal ini?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.model.hapus_soal(id_soal)
            QMessageBox.information(self, "Sukses", "Soal berhasil dihapus!")
            
            # Reload data
            self.load_soal()
    
    def import_excel(self):
        """Import soal dari file Excel"""
        id_olimpiade = self.ui.combo_pilih_olimpiade.currentData()
        if not id_olimpiade:
            QMessageBox.warning(self, "Peringatan", "Pilih olimpiade terlebih dahulu!")
            return
        
        # Buka file dialog
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Pilih File Excel", 
            "", 
            "Excel Files (*.xlsx *.xls)"
        )
        
        if not file_path:
            return
        
        try:
            # Baca file Excel
            import pandas as pd
            df = pd.read_excel(file_path)
            
            # Normalisasi nama kolom (kecilkan dan hapus spasi)
            df.columns = [str(col).lower().strip() for col in df.columns]
            
            # Validasi kolom
            required_columns = ['soal', 'a', 'b', 'c', 'd', 'jawaban']
            if not all(col in df.columns for col in required_columns):
                detected = ", ".join(df.columns)
                QMessageBox.warning(
                    self, 
                    "Error", 
                    f"File Excel harus memiliki kolom: soal, a, b, c, d, jawaban\n\nKolom terdeteksi: {detected}"
                )
                return
            
            # Ambil data hanya dari kolom yang diperlukan
            df_cleaned = df[required_columns].dropna(subset=['soal'])
            
            # Konversi ke list of dict
            data_soal = df_cleaned.to_dict('records')
            
            # Validasi jawaban
            for s in data_soal:
                if s['jawaban'] not in ['A', 'B', 'C', 'D']:
                    QMessageBox.warning(
                        self, 
                        "Error", 
                        "Kolom jawaban harus berisi A, B, C, atau D"
                    )
                    return
            
            # Import
            jumlah = self.model.import_soal_dari_excel(id_olimpiade, data_soal)
            QMessageBox.information(self, "Sukses", f"Berhasil mengimport {jumlah} soal!")
            
            # Reload
            self.load_soal()
            
        except ImportError:
            QMessageBox.warning(
                self, 
                "Error", 
                "Library pandas belum terinstall.\nInstall dengan: pip install pandas openpyxl"
            )
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal import: {str(e)}")
    
    def update_statistik(self):
        """Update statistik di dashboard"""
        stat = self.model.get_statistik_olimpiade()
        self.ui.label_stat_olim.setText(f"Olimpiade: {stat['olimpiade']}")
        self.ui.label_stat_pengguna.setText(f"Peserta: {stat['pengguna']}")
        self.ui.label_stat_pendaftaran.setText(f"Pendaftaran: {stat['pendaftaran']}")
    
    def logout(self):
        """Logout dari admin panel"""
        reply = QMessageBox.question(
            self, 
            "Konfirmasi", 
            "Yakin ingin logout?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.app.show_login()