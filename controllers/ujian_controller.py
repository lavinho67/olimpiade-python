from PyQt6.QtWidgets import QMainWindow, QMessageBox, QPushButton, QButtonGroup, QHBoxLayout, QVBoxLayout, QWidget, QLabel, QMenu, QToolButton
from PyQt6.QtCore import Qt, QTimer
from views.ujian_ui import Ui_MainWindow as UjianUI
from models import SoalModel, JawabanPesertaModel, HasilUjianModel
from utils.timer import UjianTimer
import math

class UjianWindow(QWidget):
    def __init__(self, app, main_container, id_pendaftaran):
        super().__init__()  
        self.app = app
        self.main_container = main_container
        self.id_pendaftaran = id_pendaftaran
        self.ui = UjianUI()
        self.ui.setupUi(self)

    def setCentralWidget(self, widget):
        """Mock method for QMainWindow compatibility in UI files"""
        if self.layout():
            # Clear existing layout if any
            while self.layout().count():
                child = self.layout().takeAt(0)
                if child.widget():
                    child.widget().deleteLater()
        else:
            layout = QVBoxLayout(self)
            layout.setContentsMargins(0, 0, 0, 0)
            self.setLayout(layout)
        
        self.layout().addWidget(widget)

        self.soal_model = SoalModel()
        self.jawaban_model = JawabanPesertaModel()
        self.hasil_model = HasilUjianModel()

        self.current_soal = 0
        self.total_soal = 0
        self.daftar_soal = []
        self.jawaban_user = {}
        self.palet_buttons = [] # Store buttons for color updates

        self.setWindowTitle("Ujian - Olimpiade")
        
        # Setup Radio Group (Must be before load_data_ujian because of tampilkan_soal)
        self.radio_group = QButtonGroup(self)
        self.radio_group.addButton(self.ui.radio_a)
        self.radio_group.addButton(self.ui.radio_b)
        self.radio_group.addButton(self.ui.radio_c)
        self.radio_group.addButton(self.ui.radio_d)
        self.radio_group.buttonClicked.connect(self.simpan_jawaban)

        # Setup Other Buttons & Menu
        self.ui.btn_prev.clicked.connect(self.soal_sebelumnya)
        self.ui.btn_next.clicked.connect(self.soal_selanjutnya)
        self.ui.btn_selesai.clicked.connect(self.selesai_ujian)
        self.ui.btn_selesai.hide()
        self.setup_profile_menu()

        self.timer = None # initialized in load_data_ujian
        
        # Load Data
        self.load_data_ujian()

    def load_data_ujian(self):
        """load data dari database"""
        # Ambil id_olimpiade dari pendaftaran
        from models import PendaftaranModel
        pendaftaran_model = PendaftaranModel()
        pendaftaran = pendaftaran_model.get_pendaftaran_by_id(self.id_pendaftaran)
        
        if not pendaftaran:
            QMessageBox.critical(self, "Error", "Data pendaftaran tidak ditemukan!")
            self.kembali_ke_jadwal()
            return

        id_olimpiade = pendaftaran[1] # id_olimpiade ada di kolom index 1

        self.daftar_soal = self.soal_model.get_soal_by_olimpiade(id_olimpiade)
        self.total_soal = len(self.daftar_soal)

        # Inisialisasi Timer dengan sisa waktu yang tersedia
        # (waktu_akhir = waktu_mulai + durasi)
        from models import OlimpiadeModel
        from datetime import datetime, timedelta
        
        olimpiade = OlimpiadeModel().get_olimpiade_by_id(id_olimpiade)
        durasi_menit = olimpiade[5] if olimpiade and olimpiade[5] else 120
        tgl_mulai_str = olimpiade[4]
        
        # Kalkulasi sisa detik berdasarkan waktu akhir yang seharusnya
        sekarang = datetime.now()
        formats = ['%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M']
        tgl_mulai = None
        
        for fmt in formats:
            try:
                tgl_mulai = datetime.strptime(tgl_mulai_str, fmt)
                break
            except: continue
            
        if tgl_mulai:
            tgl_akhir = tgl_mulai + timedelta(minutes=float(durasi_menit))
            sisa_detik = int((tgl_akhir - sekarang).total_seconds())
            
            # Batasi sisa detik agar tidak melebihi durasi asli (jika masuk lebih awal)
            sisa_detik = min(sisa_detik, int(durasi_menit) * 60)
            
            if sisa_detik <= 0:
                QMessageBox.warning(self, "Waktu Habis", "Maaf, sesi ujian untuk olimpiade ini sudah berakhir!")
                self.kembali_ke_jadwal()
                return
                
            self.timer = UjianTimer(sisa_detik)
        else:
            # Fallback jika parsing gagal
            self.timer = UjianTimer(durasi_menit * 60)
        self.timer.time_updated.connect(self.update_timer)
        self.timer.time_finished.connect(self.ujian_selesai_otomatis)
        self.timer.start()

        jawaban_existing = self.jawaban_model.get_jawaban_peserta(self.id_pendaftaran)
        for j in jawaban_existing:
            self.jawaban_user[j[2]] = j[3] #id_soal > jawaban

        self.setup_palet_soal()
        self.tampilkan_soal(0)
    def setup_palet_soal(self):
        """membuat grid tombol untuk palet"""

        self.clear_layout(self.ui.grid_palet)
        self.palet_buttons = []

        # Swap: Use 5 columns (resulting in 8 rows for 40 questions)
        # This fits the left panel width (280px) much better than 8 columns.
        buttons_per_row = 5
        for i in range(self.total_soal):
            row = i // buttons_per_row
            col = i % buttons_per_row 

            btn = QPushButton(str(i + 1))
            btn.setFixedSize(40, 40)
            btn.clicked.connect(lambda checked, idx=i: self.lompat_ke_soal(idx))

            self.ui.grid_palet.addWidget(btn, row, col)
            self.palet_buttons.append(btn)

    def tampilkan_soal(self, index):
        """menampilkan soal berdasarkan index"""
        if 0 <= index < self.total_soal:
            self.current_soal = index
            soal = self.daftar_soal[index]

            self.ui.info_soal.setText(f"Soal {index + 1} dari {self.total_soal}")
            self.ui.soal_text.setText(soal[2])

            self.ui.radio_a.setText(f"A. {soal[3]}")
            self.ui.radio_b.setText(f"B. {soal[4]}")
            self.ui.radio_c.setText(f"C. {soal[5]}")
            self.ui.radio_d.setText(f"D. {soal[6]}")

            id_soal = soal[0]
            if id_soal in self.jawaban_user:
                jawaban = self.jawaban_user[id_soal]
                if jawaban == 'A':
                    self.ui.radio_a.setChecked(True)
                elif jawaban == 'B':
                    self.ui.radio_b.setChecked(True)
                elif jawaban == 'C':
                    self.ui.radio_c.setChecked(True)
                elif jawaban == 'D':
                    self.ui.radio_d.setChecked(True)
            else:
                self.radio_group.setExclusive(False)
                self.ui.radio_a.setChecked(False)
                self.ui.radio_b.setChecked(False)
                self.ui.radio_c.setChecked(False)
                self.ui.radio_d.setChecked(False)
                self.radio_group.setExclusive(True)

            self.ui.btn_prev.setEnabled(index > 0)
            
            is_last = (index == self.total_soal - 1)
            self.ui.btn_next.setVisible(not is_last)
            self.ui.btn_selesai.setVisible(is_last)

            self.update_palet_warna()

    def simpan_jawaban(self, button):
        """menyimpan jawaban user"""
        id_soal = self.daftar_soal[self.current_soal][0]
        jawaban = button.text()[0]

        self.jawaban_user[id_soal] = jawaban

        is_benar = 1 if jawaban == self.daftar_soal[self.current_soal][7] else 0
        self.jawaban_model.simpan_jawaban(
            self.id_pendaftaran,
            id_soal,
            jawaban,
            is_benar
        )

        self.update_palet_warna()

    def update_palet_warna(self):
        """update warna tombol berdasarkan status jawaban"""
        for i, btn in enumerate(self.palet_buttons):
            id_soal = self.daftar_soal[i][0]

            if id_soal in self.jawaban_user:
                btn.setStyleSheet("background-color: #27ae60; color: white;")
            else:
                btn.setStyleSheet("background-color: #3498db; color: white;")

            if i == self.current_soal:
                btn.setStyleSheet("background-color: #f39c12; color: white;")

    def lompat_ke_soal(self, index):
        self.tampilkan_soal(index)

    def soal_sebelumnya(self):
        if self.current_soal > 0:
            self.tampilkan_soal(self.current_soal - 1)

    def soal_selanjutnya(self):
        if self.current_soal < self.total_soal - 1:
            self.tampilkan_soal(self.current_soal + 1)

    def update_timer(self, remaining):
        time_str = self.timer.get_time_string()
        self.ui.timer_label.setText(f"⏱️ {time_str}")
        
    def setup_profile_menu(self):
        """Circular profile button with emoji only"""
        user = self.app.get_current_user()
        if user:
            # Emoji only
            self.ui.btn_profil.setText("👤")
            self.ui.btn_profil.setFixedSize(40, 40)
            self.ui.btn_profil.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
            self.ui.btn_profil.setStyleSheet("""
                QToolButton {
                    background-color: #2563eb; color: white;
                    border: none; border-radius: 20px;
                    padding: 0px 0px 4px 0px; 
                    font-size: 20px;
                }
                QToolButton:hover {
                    background-color: #1d4ed8;
                }
            """)
            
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

    def logout(self):
        """Logout saat ujian berlangsung"""
        reply = QMessageBox.question(
            self, 
            "Konfirmasi Logout", 
            "Ujian sedang berlangsung! Jika Anda keluar sekarang, progres Anda akan tetap tersimpan tetapi waktu terus berjalan.\n\nYakin ingin keluar/logout?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            if self.timer:
                self.timer.stop()
            self.app.logout()
            self.app.show_login()

    def hitung_hasil(self):
        """menghitung hasil ujian"""
        stat = self.jawaban_model.get_statistik_jawaban(self.id_pendaftaran)

        if stat:
            total = self.total_soal
            benar = stat[1] or 0
            salah = stat[2] or 0
            tidak_dijawab = total - (benar + salah)

            skor = (benar / total * 100) if total > 0 else 0

            if skor > 95:
                medali = 'Emas'
            elif skor > 80:
                medali = 'Perak'
            elif skor > 65:
                medali = 'Perunggu'
            else: 
                medali = 'Peserta'

            return {
                'total': total,
                'benar': benar,
                'salah': salah,
                'tidak_dijawab': tidak_dijawab,
                'skor': skor,
                'medali': medali
            }
        return None
    
    def selesai_ujian(self):
        """selesai ujian (manual)"""
        reply = QMessageBox.question(
            self,
            'Selesai Ujian',
            f'Anda telah menjawab {len(self.jawaban_user)} dari {self.total_soal} soal. \n\n'
            'Apakah anda yakin ingin mengakhiri ujian?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.akhir_ujian()

    def ujian_selesai_otomatis(self):
        """ujian selesai karena waktu habis"""
        QMessageBox.warning(self, 'Waktu habis', 'Waktu ujian telah habis!')
        self.akhir_ujian()

    def akhir_ujian(self):
        """proses akhir ujian"""
        if self.timer:
            self.timer.stop()

        hasil = self.hitung_hasil()

        if hasil:
            # Simpan hasil ke database
            user = self.app.get_current_user()
            # Ambil id_olimpiade (bisa disimpan di self saat load_data_ujian sebenarnya)
            from models import PendaftaranModel
            pendaftaran = PendaftaranModel().get_pendaftaran_by_id(self.id_pendaftaran)
            id_olimpiade = pendaftaran[1]

            self.hasil_model.simpan_hasil(
                self.id_pendaftaran,
                user[0],
                id_olimpiade,
                hasil['skor'],
                hasil['medali']
            )

            result_text = f"""
            <h3>Hasil Ujian</h3>
            <p>Total Soal: {hasil['total']}</p>
            <p>Jawaban Benar: {hasil['benar']}</p>
            <p>Jawaban Salah: {hasil['salah']}</p>
            <p>Tidak Dijawab: {hasil['tidak_dijawab']}</p>
            <p><b>Skor: {hasil['skor']:.1f}</b></p>
            <p><b>Medali: {hasil['medali']}</b></p>
            """

            QMessageBox.information(self, 'Ujian Selesai', result_text)

            self.kembali_ke_jadwal()
    
    def kembali_ke_jadwal(self):
        """kembali ke beranda"""
        self.main_container.switch_page('jadwal')
    
    def clear_layout (self, layout):
        """hapus semua widget dari layout"""
        if layout is not None:
            while layout.count():
                child = layout.takeAt(0)
                if child.widget():
                    child.widget().deleteLater()

    def closeEvent(self, event):
        """saat window ditutup"""
        if self.timer:
            self.timer.stop() 
        event.accept()