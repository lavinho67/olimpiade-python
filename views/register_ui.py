# Form implementation generated from reading ui file 'views/register.ui'
from PyQt6 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 700)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.main_layout = QtWidgets.QVBoxLayout(self.centralwidget)
        
        self.container = QtWidgets.QFrame()
        self.container.setFixedWidth(400)
        self.container_layout = QtWidgets.QVBoxLayout(self.container)
        self.container_layout.setContentsMargins(30, 40, 30, 40)
        self.container_layout.setSpacing(10)

        # Judul
        self.judul = QtWidgets.QLabel("Registrasi")
        font = QtGui.QFont(); font.setPointSize(24); font.setBold(True)
        self.judul.setFont(font)
        self.judul.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.judul.setObjectName("judul")
        self.container_layout.addWidget(self.judul)
        self.container_layout.addSpacing(15)

        # Nama Lengkap
        self.nama_lengkap_label = QtWidgets.QLabel("Nama Lengkap")
        self.container_layout.addWidget(self.nama_lengkap_label)
        self.nama_input = QtWidgets.QLineEdit()
        self.nama_input.setMinimumHeight(40)
        self.container_layout.addWidget(self.nama_input)

        # Email
        self.email_label = QtWidgets.QLabel("Email")
        self.container_layout.addWidget(self.email_label)
        self.email_input = QtWidgets.QLineEdit()
        self.email_input.setMinimumHeight(40)
        self.container_layout.addWidget(self.email_input)

        # Password
        self.password_label = QtWidgets.QLabel("Password")
        self.container_layout.addWidget(self.password_label)
        self.password_input = QtWidgets.QLineEdit()
        self.password_input.setMinimumHeight(40)
        self.password_input.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.password_input.setObjectName("password_input")
        self.container_layout.addWidget(self.password_input)

        # Sekolah
        self.asal_sekolah_label = QtWidgets.QLabel("Asal Sekolah")
        self.container_layout.addWidget(self.asal_sekolah_label)
        self.sekolah_input = QtWidgets.QLineEdit()
        self.sekolah_input.setMinimumHeight(40)
        self.container_layout.addWidget(self.sekolah_input)

        # Tombol
        self.btn_register = QtWidgets.QPushButton("Daftar")
        self.btn_register.setObjectName("btn_register")
        self.btn_register.setMinimumHeight(50)
        self.container_layout.addWidget(self.btn_register)

        self.btn_back = QtWidgets.QPushButton("Kembali ke Login")
        self.btn_back.setObjectName("btn_back")
        self.btn_back.setMinimumHeight(35)
        self.container_layout.addWidget(self.btn_back)


        # Horizontal Center
        self.center_layout = QtWidgets.QHBoxLayout()
        self.center_layout.addStretch()
        self.center_layout.addWidget(self.container)
        self.center_layout.addStretch()
        
        self.main_layout.addStretch()
        self.main_layout.addLayout(self.center_layout)
        self.main_layout.addStretch()

        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Olimpiade Online - Registrasi"))
        self.nama_input.setPlaceholderText(_translate("MainWindow", "Masukkan nama lengkap..."))
        self.email_input.setPlaceholderText(_translate("MainWindow", "Masukkan email..."))
        self.password_input.setPlaceholderText(_translate("MainWindow", "Masukkan password..."))
        self.sekolah_input.setPlaceholderText(_translate("MainWindow", "Masukkan asal sekolah..."))
