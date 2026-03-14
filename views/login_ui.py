# Form implementation generated from reading ui file 'views/login.ui'
from PyQt6 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Use Layout to keep content centered
        self.main_layout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        
        self.container = QtWidgets.QFrame(parent=self.centralwidget)
        self.container.setFixedWidth(400) # Form width
        self.container.setObjectName("container")
        self.container_layout = QtWidgets.QVBoxLayout(self.container)
        self.container_layout.setContentsMargins(30, 40, 30, 40)
        self.container_layout.setSpacing(15)

        # Judul
        self.label = QtWidgets.QLabel("Olimpiade Online")
        font = QtGui.QFont(); font.setPointSize(24); font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label.setObjectName("label")
        self.container_layout.addWidget(self.label)
        self.container_layout.addSpacing(20)

        # Email
        self.label_2 = QtWidgets.QLabel("Email")
        self.container_layout.addWidget(self.label_2)
        self.email_input = QtWidgets.QLineEdit()
        self.email_input.setMinimumHeight(45)
        self.email_input.setObjectName("email_input")
        self.container_layout.addWidget(self.email_input)

        # Password
        self.label_3 = QtWidgets.QLabel("Password")
        self.container_layout.addWidget(self.label_3)
        self.password_input = QtWidgets.QLineEdit()
        self.password_input.setMinimumHeight(45)
        self.password_input.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.password_input.setObjectName("password_input")
        self.container_layout.addWidget(self.password_input)

        # Tombol
        self.btn_login = QtWidgets.QPushButton("Login")
        self.btn_login.setObjectName("btn_login")
        self.btn_login.setMinimumHeight(50)
        self.container_layout.addWidget(self.btn_login)

        self.btn_register = QtWidgets.QPushButton("Belum punya akun? Daftar")
        self.btn_register.setObjectName("btn_register")
        self.btn_register.setMinimumHeight(35)
        self.container_layout.addWidget(self.btn_register)


        # Center the container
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
        MainWindow.setWindowTitle(_translate("MainWindow", "Olimpiade Online - Login"))
        self.email_input.setPlaceholderText(_translate("MainWindow", "Masukkan email..."))
        self.password_input.setPlaceholderText(_translate("MainWindow", "Masukkan password..."))
