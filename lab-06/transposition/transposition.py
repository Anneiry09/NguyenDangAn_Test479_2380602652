# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(600, 450)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Tiêu đề
        self.label_title = QtWidgets.QLabel(self.centralwidget)
        self.label_title.setGeometry(QtCore.QRect(150, 10, 300, 50))
        font = QtGui.QFont()
        font.setPointSize(24)
        self.label_title.setFont(font)
        self.label_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_title.setObjectName("label_title")

        # Nhãn Input
        self.label_text = QtWidgets.QLabel(self.centralwidget)
        self.label_text.setGeometry(QtCore.QRect(50, 80, 100, 20))
        self.label_text.setObjectName("label_text")

        # Ô nhập văn bản
        self.txt_input = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_input.setGeometry(QtCore.QRect(50, 110, 500, 80))
        self.txt_input.setObjectName("txt_input")

        # Nhãn Key
        self.label_key = QtWidgets.QLabel(self.centralwidget)
        self.label_key.setGeometry(QtCore.QRect(50, 210, 50, 20))
        self.label_key.setObjectName("label_key")

        # Ô nhập Key
        self.txt_key = QtWidgets.QLineEdit(self.centralwidget)
        self.txt_key.setGeometry(QtCore.QRect(100, 210, 100, 25))
        self.txt_key.setObjectName("txt_key")

        # Nút Encrypt
        self.btn_encrypt = QtWidgets.QPushButton(self.centralwidget)
        self.btn_encrypt.setGeometry(QtCore.QRect(250, 205, 100, 35))
        self.btn_encrypt.setObjectName("btn_encrypt")

        # Nút Decrypt
        self.btn_decrypt = QtWidgets.QPushButton(self.centralwidget)
        self.btn_decrypt.setGeometry(QtCore.QRect(370, 205, 100, 35))
        self.btn_decrypt.setObjectName("btn_decrypt")

        # Nhãn Output
        self.label_result = QtWidgets.QLabel(self.centralwidget)
        self.label_result.setGeometry(QtCore.QRect(50, 260, 100, 20))
        self.label_result.setObjectName("label_result")

        # Ô xuất kết quả
        self.txt_output = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_output.setGeometry(QtCore.QRect(50, 290, 500, 80))
        self.txt_output.setObjectName("txt_output")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 600, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Transposition Cipher Tool"))
        self.label_title.setText(_translate("MainWindow", "TRANSPOSITION"))
        self.label_text.setText(_translate("MainWindow", "Input Text:"))
        self.label_key.setText(_translate("MainWindow", "Key (Số nguyên):"))
        self.btn_encrypt.setText(_translate("MainWindow", "Encrypt"))
        self.btn_decrypt.setText(_translate("MainWindow", "Decrypt"))
        self.label_result.setText(_translate("MainWindow", "Output Text:"))