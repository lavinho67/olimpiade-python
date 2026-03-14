from PyQt6 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1100, 800)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        self.main_layout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Header - Modern & Standardized
        self.header_frame = QtWidgets.QFrame(parent=self.centralwidget)
        self.header_frame.setMinimumSize(QtCore.QSize(0, 70))
        self.header_frame.setStyleSheet("background-color: white; border-bottom: 1px solid #e2e8f0;")
        self.header_layout = QtWidgets.QHBoxLayout(self.header_frame)
        self.header_layout.setContentsMargins(30, 0, 30, 0)
        
        self.judul = QtWidgets.QLabel("🏆 Olimpiade")
        font = QtGui.QFont(); font.setPointSize(16); font.setBold(True)
        self.judul.setFont(font)
        self.judul.setObjectName("judul")
        self.header_layout.addWidget(self.judul)
        
        self.header_layout.addStretch()
        
        self.timer_label = QtWidgets.QLabel("⏱️ 00:00:00")
        self.timer_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #dc2626; padding: 5px 15px; background: #fff1f2; border-radius: 8px;")
        self.header_layout.addWidget(self.timer_label)
        
        self.header_layout.addSpacing(20)
        
        self.btn_profil = QtWidgets.QToolButton()
        self.btn_profil.setMinimumSize(QtCore.QSize(45, 45))
        self.btn_profil.setObjectName("btn_profil")
        self.header_layout.addWidget(self.btn_profil)
        
        self.main_layout.addWidget(self.header_frame)
        
        # Content - Two Panel Layout (Palet Left, Question Right)
        self.content_container = QtWidgets.QHBoxLayout()
        self.content_container.setContentsMargins(30, 30, 30, 30)
        self.content_container.setSpacing(30)
        
        # Left Panel - Palet Soal
        self.left_panel = QtWidgets.QFrame()
        self.left_panel.setFixedWidth(280)
        self.left_panel.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #e2e8f0;")
        self.left_layout = QtWidgets.QVBoxLayout(self.left_panel)
        self.left_layout.setContentsMargins(20, 20, 20, 20)
        
        self.label_palet = QtWidgets.QLabel("Nomor Soal")
        self.label_palet.setStyleSheet("font-weight: bold; font-size: 14px; color: #1e293b;")
        self.left_layout.addWidget(self.label_palet)
        
        self.palet_widget = QtWidgets.QWidget()
        self.grid_palet = QtWidgets.QGridLayout(self.palet_widget)
        self.grid_palet.setSpacing(8)
        self.left_layout.addWidget(self.palet_widget)
        
        self.left_layout.addStretch()
        
        # Legend (Optional but pro)
        self.legend_layout = QtWidgets.QVBoxLayout()
        self.left_layout.addLayout(self.legend_layout)
        
        self.content_container.addWidget(self.left_panel)
        
        # Right Panel - Question & Navigation
        self.right_panel = QtWidgets.QFrame()
        self.right_panel.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #e2e8f0;")
        self.right_layout = QtWidgets.QVBoxLayout(self.right_panel)
        self.right_layout.setContentsMargins(40, 40, 40, 40)
        
        self.info_soal = QtWidgets.QLabel("Soal 1 dari 40")
        self.info_soal.setStyleSheet("color: #64748b; font-size: 14px; font-weight: 500;")
        self.right_layout.addWidget(self.info_soal)
        
        self.soal_text = QtWidgets.QLabel("Loading soal...")
        self.soal_text.setFont(QtGui.QFont("Segoe UI", 12))
        self.soal_text.setWordWrap(True)
        self.soal_text.setStyleSheet("color: #1e293b; margin-top: 10px; margin-bottom: 20px;")
        self.right_layout.addWidget(self.soal_text)
        
        self.options_container = QtWidgets.QVBoxLayout()
        self.options_container.setSpacing(12)
        
        # A
        self.radio_a = QtWidgets.QRadioButton("Option A")
        self.radio_a.setStyleSheet("QRadioButton { padding: 10px; font-size: 14px; border: 1px solid #f1f5f9; border-radius: 8px; } QRadioButton:hover { background-color: #f8fafc; }")
        self.options_container.addWidget(self.radio_a)
        # B
        self.radio_b = QtWidgets.QRadioButton("Option B")
        self.radio_b.setStyleSheet("QRadioButton { padding: 10px; font-size: 14px; border: 1px solid #f1f5f9; border-radius: 8px; } QRadioButton:hover { background-color: #f8fafc; }")
        self.options_container.addWidget(self.radio_b)
        # C
        self.radio_c = QtWidgets.QRadioButton("Option C")
        self.radio_c.setStyleSheet("QRadioButton { padding: 10px; font-size: 14px; border: 1px solid #f1f5f9; border-radius: 8px; } QRadioButton:hover { background-color: #f8fafc; }")
        self.options_container.addWidget(self.radio_c)
        # D
        self.radio_d = QtWidgets.QRadioButton("Option D")
        self.radio_d.setStyleSheet("QRadioButton { padding: 10px; font-size: 14px; border: 1px solid #f1f5f9; border-radius: 8px; } QRadioButton:hover { background-color: #f8fafc; }")
        self.options_container.addWidget(self.radio_d)
        
        self.right_layout.addLayout(self.options_container)
        self.right_layout.addStretch()
        
        # Bottom Navigation (Prev, Next, Finish)
        self.nav_layout = QtWidgets.QHBoxLayout()
        self.btn_prev = QtWidgets.QPushButton("← Sebelumnya")
        self.btn_prev.setMinimumSize(QtCore.QSize(150, 45))
        self.btn_prev.setStyleSheet("background-color: #f1f5f9; color: #475569; font-weight: bold; border-radius: 8px;")
        self.nav_layout.addWidget(self.btn_prev)
        
        self.nav_layout.addStretch()
        
        self.btn_next = QtWidgets.QPushButton("Halaman Selanjutnya →")
        self.btn_next.setMinimumSize(QtCore.QSize(180, 45))
        self.btn_next.setStyleSheet("background-color: #2563eb; color: white; font-weight: bold; border-radius: 8px;")
        self.nav_layout.addWidget(self.btn_next)
        
        self.btn_selesai = QtWidgets.QPushButton("🏁 Selesai Ujian")
        self.btn_selesai.setMinimumSize(QtCore.QSize(150, 45))
        self.btn_selesai.setStyleSheet("background-color: #059669; color: white; font-weight: bold; border-radius: 8px; margin-left: 10px;")
        self.nav_layout.addWidget(self.btn_selesai)
        
        self.right_layout.addLayout(self.nav_layout)
        self.content_container.addWidget(self.right_panel)
        
        self.main_layout.addLayout(self.content_container)
        
        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Ujian Online"))
