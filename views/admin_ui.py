from PyQt6 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1000, 700)
        
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        self.main_layout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Header
        self.header_frame = QtWidgets.QFrame()
        self.header_frame.setMinimumHeight(60)
        self.header_frame.setMaximumHeight(60)
        self.header_frame.setObjectName("header_frame")
        self.header_layout = QtWidgets.QHBoxLayout(self.header_frame)
        self.header_layout.setContentsMargins(20, 0, 20, 0)
        
        self.judul_app = QtWidgets.QLabel("Admin Panel - Olimpiade Online")
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.judul_app.setFont(font)
        self.judul_app.setObjectName("judul_app")
        self.header_layout.addWidget(self.judul_app)
        
        self.header_layout.addStretch()
        
        # Stats in header
        self.stat_layout = QtWidgets.QHBoxLayout()
        self.stat_layout.setSpacing(20)
        
        self.label_stat_olim = QtWidgets.QLabel("Olimpiade: 0")
        self.label_stat_pengguna = QtWidgets.QLabel("Peserta: 0")
        self.label_stat_pendaftaran = QtWidgets.QLabel("Pendaftaran: 0")
        
        stat_font = QtGui.QFont()
        stat_font.setBold(True)
        
        for lbl in [self.label_stat_olim, self.label_stat_pengguna, self.label_stat_pendaftaran]:
            lbl.setFont(stat_font)
            lbl.setStyleSheet("color: #666;")
            self.stat_layout.addWidget(lbl)
            
        self.header_layout.addLayout(self.stat_layout)
        self.header_layout.addSpacing(40)
        
        self.btn_profile = QtWidgets.QPushButton("Admin")
        self.btn_profile.setMinimumSize(QtCore.QSize(100, 35))
        self.btn_profile.setObjectName("btn_profile")
        self.header_layout.addWidget(self.btn_profile)
        
        self.main_layout.addWidget(self.header_frame)
        
        # Content with Tabs
        self.tabWidget = QtWidgets.QTabWidget()
        self.tabWidget.setObjectName("tabWidget")
        
        # Tab Olimpiade
        self.tab_olimpiade = QtWidgets.QWidget()
        self.tab_olimpiade_layout = QtWidgets.QHBoxLayout(self.tab_olimpiade)
        
        # Table Olimpiade (Left)
        self.table_olimpiade = QtWidgets.QTableWidget()
        self.table_olimpiade.setObjectName("table_olimpiade")
        self.tab_olimpiade_layout.addWidget(self.table_olimpiade, 2)
        
        # Form Olimpiade (Right)
        self.form_olimpiade = QtWidgets.QFrame()
        self.form_olimpiade.setFixedWidth(300)
        self.form_layout = QtWidgets.QVBoxLayout(self.form_olimpiade)
        
        self.form_layout.addWidget(QtWidgets.QLabel("<b>Tambah Olimpiade</b>"))
        
        self.form_layout.addWidget(QtWidgets.QLabel("Judul Olimpiade"))
        self.input_judul = QtWidgets.QLineEdit()
        self.form_layout.addWidget(self.input_judul)
        
        self.form_layout.addWidget(QtWidgets.QLabel("Kategori"))
        self.combo_kategori = QtWidgets.QComboBox()
        self.form_layout.addWidget(self.combo_kategori)
        
        self.form_layout.addWidget(QtWidgets.QLabel("Tanggal Mulai (YYYY-MM-DD HH:MM)"))
        self.input_tanggal = QtWidgets.QLineEdit()
        self.form_layout.addWidget(self.input_tanggal)
        
        self.form_layout.addWidget(QtWidgets.QLabel("Durasi (Menit)"))
        self.input_durasi = QtWidgets.QLineEdit()
        self.form_layout.addWidget(self.input_durasi)
        
        self.form_layout.addWidget(QtWidgets.QLabel("Kuota Peserta"))
        self.input_kuota = QtWidgets.QLineEdit()
        self.form_layout.addWidget(self.input_kuota)
        
        self.btn_tambah_olimpiade = QtWidgets.QPushButton("Tambah Olimpiade")
        self.btn_tambah_olimpiade.setObjectName("btn_tambah_olimpiade")
        self.btn_tambah_olimpiade.setMinimumHeight(40)
        self.form_layout.addWidget(self.btn_tambah_olimpiade)
        
        self.form_layout.addStretch()
        self.tab_olimpiade_layout.addWidget(self.form_olimpiade)
        
        self.tabWidget.addTab(self.tab_olimpiade, "Kelola Olimpiade")
        
        # Tab Soal
        self.tab_soal = QtWidgets.QWidget()
        self.tab_soal_main_layout = QtWidgets.QVBoxLayout(self.tab_soal)
        
        # Top bar for Soal (Select Olimpiade)
        self.soal_top_bar = QtWidgets.QHBoxLayout()
        self.soal_top_bar.addWidget(QtWidgets.QLabel("Pilih Olimpiade:"))
        self.combo_pilih_olimpiade = QtWidgets.QComboBox()
        self.combo_pilih_olimpiade.setMinimumWidth(300)
        self.soal_top_bar.addWidget(self.combo_pilih_olimpiade)
        
        self.label_jumlah_soal = QtWidgets.QLabel("Total: 0 Soal")
        self.label_jumlah_soal.setStyleSheet("font-weight: bold; color: #2c3e50; margin-left: 20px;")
        self.soal_top_bar.addWidget(self.label_jumlah_soal)
        
        self.soal_top_bar.addStretch()
        self.btn_import_excel = QtWidgets.QPushButton("Import Excel")
        self.soal_top_bar.addWidget(self.btn_import_excel)
        self.tab_soal_main_layout.addLayout(self.soal_top_bar)
        
        # Table & Form Soal
        self.tab_soal_content_layout = QtWidgets.QHBoxLayout()
        
        # Table Soal (Left)
        self.table_soal = QtWidgets.QTableWidget()
        self.table_soal.setObjectName("table_soal")
        self.tab_soal_content_layout.addWidget(self.table_soal, 2)
        
        # Form Soal (Right)
        self.form_soal = QtWidgets.QFrame()
        self.form_soal.setFixedWidth(350)
        self.form_soal_layout = QtWidgets.QVBoxLayout(self.form_soal)
        
        self.form_soal_layout.addWidget(QtWidgets.QLabel("<b>Tambah Soal</b>"))
        
        self.form_soal_layout.addWidget(QtWidgets.QLabel("Teks Soal"))
        self.input_soal = QtWidgets.QTextEdit()
        self.input_soal.setMaximumHeight(100)
        self.form_soal_layout.addWidget(self.input_soal)
        
        # Grid for options
        self.grid_options = QtWidgets.QGridLayout()
        self.grid_options.addWidget(QtWidgets.QLabel("A:"), 0, 0)
        self.input_pilihan_a = QtWidgets.QLineEdit()
        self.grid_options.addWidget(self.input_pilihan_a, 0, 1)
        
        self.grid_options.addWidget(QtWidgets.QLabel("B:"), 1, 0)
        self.input_pilihan_b = QtWidgets.QLineEdit()
        self.grid_options.addWidget(self.input_pilihan_b, 1, 1)
        
        self.grid_options.addWidget(QtWidgets.QLabel("C:"), 2, 0)
        self.input_pilihan_c = QtWidgets.QLineEdit()
        self.grid_options.addWidget(self.input_pilihan_c, 2, 1)
        
        self.grid_options.addWidget(QtWidgets.QLabel("D:"), 3, 0)
        self.input_pilihan_d = QtWidgets.QLineEdit()
        self.grid_options.addWidget(self.input_pilihan_d, 3, 1)
        
        self.form_soal_layout.addLayout(self.grid_options)
        
        self.form_soal_layout.addWidget(QtWidgets.QLabel("Jawaban Benar"))
        self.combo_jawaban = QtWidgets.QComboBox()
        self.form_soal_layout.addWidget(self.combo_jawaban)
        
        self.btn_tambah_soal = QtWidgets.QPushButton("Tambah Soal")
        self.btn_tambah_soal.setObjectName("btn_tambah_soal")
        self.btn_tambah_soal.setMinimumHeight(40)
        self.form_soal_layout.addWidget(self.btn_tambah_soal)
        
        self.form_soal_layout.addStretch()
        self.tab_soal_content_layout.addWidget(self.form_soal)
        
        self.tab_soal_main_layout.addLayout(self.tab_soal_content_layout)
        
        self.tabWidget.addTab(self.tab_soal, "Kelola Soal")
        
        self.main_layout.addWidget(self.tabWidget)
        
        MainWindow.setCentralWidget(self.centralwidget)
        
        # Styling
        MainWindow.setStyleSheet("""
            QMainWindow { background-color: #f0f2f5; }
            #header_frame { background-color: #ffffff; border-bottom: 1px solid #ddd; }
            #judul_app { color: #2c3e50; }
            QTabWidget::pane { border: 1px solid #ddd; background: white; border-radius: 5px; }
            QTabBar::tab { background: #e1e4e8; padding: 10px 20px; border-top-left-radius: 5px; border-top-right-radius: 5px; margin-right: 2px; }
            QTabBar::tab:selected { background: white; border-bottom: none; font-weight: bold; }
            #btn_tambah_olimpiade, #btn_tambah_soal { 
                background-color: #3498db; color: white; border: none; 
                border-radius: 5px; font-weight: bold; 
            }
            #btn_tambah_olimpiade:hover, #btn_tambah_soal:hover { 
                background-color: #2980b9; 
            }
            QLineEdit, QTextEdit, QComboBox { border: 1px solid #ccc; border-radius: 5px; padding: 5px; background: white; }
            QTableWidget { gridline-color: #eee; border: none; }
            QHeaderView::section { background-color: #f8f9fa; padding: 5px; border: 1px solid #eee; font-weight: bold; }
        """)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Admin Panel - Olimpiade Online"))
