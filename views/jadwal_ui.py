# Form implementation generated from reading ui file 'views/jadwal.ui'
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
        
        # Header Area - Standardized with Beranda
        self.header_frame = QtWidgets.QFrame(parent=self.centralwidget)
        self.header_frame.setMinimumSize(QtCore.QSize(0, 70))
        self.header_frame.setObjectName("header_frame")
        self.header_layout = QtWidgets.QHBoxLayout(self.header_frame)
        self.header_layout.setContentsMargins(30, 0, 30, 0)
        
        self.judul_app = QtWidgets.QLabel("🏆 Jadwal Olimpiade")
        font = QtGui.QFont(); font.setPointSize(18); font.setBold(True)
        self.judul_app.setFont(font)
        self.judul_app.setObjectName("judul_app")
        self.header_layout.addWidget(self.judul_app)
        self.header_layout.addStretch()
        
        self.btn_profil = QtWidgets.QToolButton() # Changed to match Beranda naming
        self.btn_profil.setMinimumSize(QtCore.QSize(45, 45))
        self.btn_profil.setObjectName("btn_profil")
        self.header_layout.addWidget(self.btn_profil)
        self.main_layout.addWidget(self.header_frame)

        # Content Area - Wrapped in QScrollArea for "page-wide" scrolling
        self.scroll_area = QtWidgets.QScrollArea(parent=self.centralwidget)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
        self.scroll_area.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll_area.setObjectName("scroll_area")
        
        self.scroll_widget = QtWidgets.QWidget()
        self.content_layout = QtWidgets.QVBoxLayout(self.scroll_widget)
        self.content_layout.setContentsMargins(40, 30, 40, 30)
        self.content_layout.setSpacing(15)

        self.label_section = QtWidgets.QLabel("Jadwal Ujian Aktif")
        font_sec = QtGui.QFont(); font_sec.setPointSize(14); font_sec.setBold(True)
        self.label_section.setFont(font_sec)
        self.content_layout.addWidget(self.label_section)

        # List of schedule
        self.list_jadwal = QtWidgets.QListWidget()
        self.list_jadwal.setObjectName("list_jadwal")
        self.list_jadwal.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
        self.list_jadwal.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.list_jadwal.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.content_layout.addWidget(self.list_jadwal)

        self.scroll_area.setWidget(self.scroll_widget)
        self.main_layout.addWidget(self.scroll_area)

        # Bottom Navigation
        self.bottom_nav = QtWidgets.QFrame()
        self.bottom_nav.setMinimumSize(QtCore.QSize(0, 80))
        self.bottom_nav.setObjectName("bottom_nav")
        self.nav_layout = QtWidgets.QHBoxLayout(self.bottom_nav)
        self.nav_layout.setContentsMargins(100, 0, 100, 0)
        self.nav_layout.setSpacing(30)

        self.btn_beranda = QtWidgets.QPushButton("🏠 Beranda")
        self.btn_beranda.setMinimumHeight(50)
        self.nav_layout.addWidget(self.btn_beranda)

        self.btn_jadwal = QtWidgets.QPushButton("📅 Jadwal")
        self.btn_jadwal.setMinimumHeight(50)
        self.btn_jadwal.setCheckable(True)
        self.btn_jadwal.setChecked(True)
        self.nav_layout.addWidget(self.btn_jadwal)

        self.btn_pengumuman = QtWidgets.QPushButton("ℹ️ Info")
        self.btn_pengumuman.setMinimumHeight(50)
        self.nav_layout.addWidget(self.btn_pengumuman)

        self.btn_riwayat = QtWidgets.QPushButton("📋 Riwayat")
        self.btn_riwayat.setMinimumHeight(50)
        self.nav_layout.addWidget(self.btn_riwayat)

        self.main_layout.addWidget(self.bottom_nav)

        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Jadwal - Olimpiade Online"))
