# Form implementation generated from reading ui file 'views/beranda.ui'
from PyQt6 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1000, 700) # Ukuran landscape
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.main_layout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # Header
        self.header_frame = QtWidgets.QFrame(parent=self.centralwidget)
        self.header_frame.setMinimumSize(QtCore.QSize(0, 70))
        self.header_frame.setObjectName("header_frame")
        self.header_layout = QtWidgets.QHBoxLayout(self.header_frame)
        self.header_layout.setContentsMargins(30, 0, 30, 0)
        
        self.judul_app = QtWidgets.QLabel("🏆 Olimpiade Online")
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.judul_app.setFont(font)
        self.judul_app.setObjectName("judul_app")
        self.header_layout.addWidget(self.judul_app)
        self.header_layout.addStretch()
        
        self.btn_profil = QtWidgets.QToolButton()
        self.btn_profil.setMinimumSize(QtCore.QSize(45, 45))
        self.btn_profil.setObjectName("btn_profil")
        self.header_layout.addWidget(self.btn_profil)
        self.main_layout.addWidget(self.header_frame)

        # Content - Grid-like horizontal cards
        self.scrollArea = QtWidgets.QScrollArea(parent=self.centralwidget)
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setObjectName("scrollArea")
        self.scrollAreaWidgetContents = QtWidgets.QWidget()
        self.scroll_layout = QtWidgets.QVBoxLayout(self.scrollAreaWidgetContents)
        self.scroll_layout.setContentsMargins(40, 30, 40, 30)
        self.scroll_layout.setSpacing(20)

        self.label_section = QtWidgets.QLabel("Olimpiade Mendatang")
        font_sec = QtGui.QFont()
        font_sec.setPointSize(14)
        font_sec.setBold(True)
        self.label_section.setFont(font_sec)
        self.scroll_layout.addWidget(self.label_section)

        # Container untuk 3 daftar olimpiade (supaya menurun alias berdiri seperti kolom)
        self.lists_layout = QtWidgets.QHBoxLayout()
        self.lists_layout.setSpacing(20)

        self.olimpiade_1 = QtWidgets.QListWidget()
        self.olimpiade_1.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.olimpiade_1.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.olimpiade_1.setObjectName("olimpiade_1")
        self.lists_layout.addWidget(self.olimpiade_1)

        self.olimpiade_2 = QtWidgets.QListWidget()
        self.olimpiade_2.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.olimpiade_2.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.olimpiade_2.setObjectName("olimpiade_2")
        self.lists_layout.addWidget(self.olimpiade_2)

        self.olimpiade_3 = QtWidgets.QListWidget()
        self.olimpiade_3.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.olimpiade_3.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.olimpiade_3.setObjectName("olimpiade_3")
        self.lists_layout.addWidget(self.olimpiade_3)

        self.scroll_layout.addLayout(self.lists_layout)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)
        self.main_layout.addWidget(self.scrollArea)

        # Bottom Navigation - Wide version
        self.bottom_nav = QtWidgets.QFrame()
        self.bottom_nav.setMinimumSize(QtCore.QSize(0, 80))
        self.bottom_nav.setObjectName("bottom_nav")
        self.nav_layout = QtWidgets.QHBoxLayout(self.bottom_nav)
        self.nav_layout.setContentsMargins(100, 0, 100, 0)
        self.nav_layout.setSpacing(30)

        self.beranda = QtWidgets.QPushButton("🏠 Beranda")
        self.beranda.setMinimumHeight(50)
        self.nav_layout.addWidget(self.beranda)

        self.jadwal = QtWidgets.QPushButton("📅 Jadwal")
        self.jadwal.setMinimumHeight(50)
        self.nav_layout.addWidget(self.jadwal)

        self.pengumuman = QtWidgets.QPushButton("ℹ️ Info")
        self.pengumuman.setMinimumHeight(50)
        self.nav_layout.addWidget(self.pengumuman)

        self.riwayat = QtWidgets.QPushButton("📋 Riwayat")
        self.riwayat.setMinimumHeight(50)
        self.nav_layout.addWidget(self.riwayat)

        self.main_layout.addWidget(self.bottom_nav)

        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Olimpiade Online - Beranda"))
