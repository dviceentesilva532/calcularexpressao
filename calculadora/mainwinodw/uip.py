# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'uip.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QLineEdit,
    QMainWindow, QPushButton, QSizePolicy, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(238, 270)
        MainWindow.setMinimumSize(QSize(0, 0))
        MainWindow.setMaximumSize(QSize(250, 270))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"QLabel#label{\n"
"  color: #464d55;\n"
"  font-weight: 600;\n"
"\n"
"}\n"
"\n"
"QLineEdit#lineEdit{\n"
"background-color:rgb(0, 85, 127)\n"
"}\n"
"\n"
"QLineEdit{\n"
"background-color:rgb(255, 68, 51)\n"
"}\n"
"\n"
"QPushButton{\n"
"	color:rgb(85, 85, 0);\n"
"	font-weight: 700;\n"
"	background-color:rgb(0, 0, 0)\n"
"}")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(-1, 0, -1, -1)
        self.pushButton_7 = QPushButton(self.centralwidget)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setMinimumSize(QSize(50, 40))
        self.pushButton_7.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_7, 3, 0, 1, 1)

        self.pushButton_4 = QPushButton(self.centralwidget)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setMinimumSize(QSize(50, 40))
        self.pushButton_4.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_4, 2, 1, 1, 1)

        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(50, 0))

        self.gridLayout.addWidget(self.label, 0, 3, 1, 1)

        self.pushButton_15 = QPushButton(self.centralwidget)
        self.pushButton_15.setObjectName(u"pushButton_15")
        self.pushButton_15.setMinimumSize(QSize(50, 40))
        self.pushButton_15.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_15, 4, 3, 1, 1)

        self.pushButton_14 = QPushButton(self.centralwidget)
        self.pushButton_14.setObjectName(u"pushButton_14")
        self.pushButton_14.setMinimumSize(QSize(50, 40))
        self.pushButton_14.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_14, 4, 2, 1, 1)

        self.lineEdit_2 = QLineEdit(self.centralwidget)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setMinimumSize(QSize(40, 10))
        self.lineEdit_2.setMaximumSize(QSize(40, 20))

        self.gridLayout.addWidget(self.lineEdit_2, 0, 2, 1, 1)

        self.pushButton_9 = QPushButton(self.centralwidget)
        self.pushButton_9.setObjectName(u"pushButton_9")
        self.pushButton_9.setMinimumSize(QSize(50, 40))
        self.pushButton_9.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_9, 3, 2, 1, 1)

        self.pushButton_8 = QPushButton(self.centralwidget)
        self.pushButton_8.setObjectName(u"pushButton_8")
        self.pushButton_8.setMinimumSize(QSize(50, 40))
        self.pushButton_8.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_8, 3, 1, 1, 1)

        self.pushButton_3 = QPushButton(self.centralwidget)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setMinimumSize(QSize(50, 40))
        self.pushButton_3.setMaximumSize(QSize(50, 50))
        self.pushButton_3.setStyleSheet(u"background-color:rgb(85, 255, 0);\n"
"color:rgb(0, 0, 0)")

        self.gridLayout.addWidget(self.pushButton_3, 1, 2, 1, 1)

        self.pushButton_6 = QPushButton(self.centralwidget)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setMinimumSize(QSize(50, 40))
        self.pushButton_6.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_6, 2, 0, 1, 1)

        self.pushButton_2 = QPushButton(self.centralwidget)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setMinimumSize(QSize(50, 40))
        self.pushButton_2.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_2, 1, 1, 1, 1)

        self.pushButton_11 = QPushButton(self.centralwidget)
        self.pushButton_11.setObjectName(u"pushButton_11")
        self.pushButton_11.setMinimumSize(QSize(50, 40))
        self.pushButton_11.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_11, 1, 3, 1, 1)

        self.pushButton_13 = QPushButton(self.centralwidget)
        self.pushButton_13.setObjectName(u"pushButton_13")
        self.pushButton_13.setMinimumSize(QSize(50, 40))
        self.pushButton_13.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_13, 3, 3, 1, 1)

        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setMinimumSize(QSize(50, 40))
        self.pushButton.setMaximumSize(QSize(50, 50))
        self.pushButton.setStyleSheet(u"color:rgb(0, 255, 255)")

        self.gridLayout.addWidget(self.pushButton, 1, 0, 1, 1)

        self.pushButton_10 = QPushButton(self.centralwidget)
        self.pushButton_10.setObjectName(u"pushButton_10")
        self.pushButton_10.setMinimumSize(QSize(50, 40))
        self.pushButton_10.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_10, 4, 1, 1, 1)

        self.lineEdit = QLineEdit(self.centralwidget)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(40, 10))
        self.lineEdit.setMaximumSize(QSize(40, 20))

        self.gridLayout.addWidget(self.lineEdit, 0, 0, 1, 1)

        self.pushButton_16 = QPushButton(self.centralwidget)
        self.pushButton_16.setObjectName(u"pushButton_16")
        self.pushButton_16.setMinimumSize(QSize(50, 40))
        self.pushButton_16.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_16, 4, 0, 1, 1)

        self.lineEdit_3 = QLineEdit(self.centralwidget)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        self.lineEdit_3.setMinimumSize(QSize(40, 10))
        self.lineEdit_3.setMaximumSize(QSize(40, 20))

        self.gridLayout.addWidget(self.lineEdit_3, 0, 1, 1, 1)

        self.pushButton_5 = QPushButton(self.centralwidget)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setMinimumSize(QSize(50, 40))
        self.pushButton_5.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_5, 2, 2, 1, 1)

        self.pushButton_12 = QPushButton(self.centralwidget)
        self.pushButton_12.setObjectName(u"pushButton_12")
        self.pushButton_12.setMinimumSize(QSize(50, 40))
        self.pushButton_12.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.pushButton_12, 2, 3, 1, 1)


        self.gridLayout_2.addLayout(self.gridLayout, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.pushButton_7.setText(QCoreApplication.translate("MainWindow", u"7", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"5", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"result", None))
        self.pushButton_15.setText(QCoreApplication.translate("MainWindow", u"/", None))
        self.pushButton_14.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.lineEdit_2.setText("")
        self.lineEdit_2.setPlaceholderText(QCoreApplication.translate("MainWindow", u"c", None))
        self.pushButton_9.setText(QCoreApplication.translate("MainWindow", u"9", None))
        self.pushButton_8.setText(QCoreApplication.translate("MainWindow", u"8", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"3", None))
        self.pushButton_6.setText(QCoreApplication.translate("MainWindow", u"4", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"2", None))
        self.pushButton_11.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.pushButton_13.setText(QCoreApplication.translate("MainWindow", u"x", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"1", None))
        self.pushButton_10.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.lineEdit.setText("")
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"aX2", None))
        self.pushButton_16.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.lineEdit_3.setText("")
        self.lineEdit_3.setPlaceholderText(QCoreApplication.translate("MainWindow", u"bX", None))
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"6", None))
        self.pushButton_12.setText(QCoreApplication.translate("MainWindow", u"-", None))
    # retranslateUi

