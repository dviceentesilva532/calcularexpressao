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
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QLayout,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(250, 290)
        MainWindow.setMinimumSize(QSize(250, 0))
        MainWindow.setMaximumSize(QSize(270, 300))
        palette = QPalette()
        brush = QBrush(QColor(170, 85, 255, 255))
        brush.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        MainWindow.setPalette(palette)
        MainWindow.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.actionhistorico = QAction(MainWindow)
        self.actionhistorico.setObjectName(u"actionhistorico")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setMaximumSize(QSize(270, 300))
        self.centralwidget.setStyleSheet(u"QLabel{\n"
"  color: #464d55;\n"
"  font-weight: 600;\n"
"\n"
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
"}\n"
"\n"
"")
        self.gridLayout_3 = QGridLayout(self.centralwidget)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setSizeConstraint(QLayout.SizeConstraint.SetMinimumSize)
        self.gridLayout_2.setHorizontalSpacing(12)
        self.gridLayout_2.setVerticalSpacing(0)
        self.gridLayout_2.setContentsMargins(10, 50, 10, 0)
        self.linhaC = QLineEdit(self.centralwidget)
        self.linhaC.setObjectName(u"linhaC")
        self.linhaC.setMinimumSize(QSize(30, 10))
        self.linhaC.setMaximumSize(QSize(50, 20))

        self.gridLayout_2.addWidget(self.linhaC, 0, 4, 1, 1)

        self.resolt = QLabel(self.centralwidget)
        self.resolt.setObjectName(u"resolt")
        self.resolt.setMinimumSize(QSize(50, 20))
        self.resolt.setMaximumSize(QSize(70, 70))

        self.gridLayout_2.addWidget(self.resolt, 0, 5, 1, 1, Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignBottom)

        self.linhaB = QLineEdit(self.centralwidget)
        self.linhaB.setObjectName(u"linhaB")
        self.linhaB.setMinimumSize(QSize(30, 10))
        self.linhaB.setMaximumSize(QSize(50, 20))

        self.gridLayout_2.addWidget(self.linhaB, 0, 2, 1, 1)

        self.textBC = QLabel(self.centralwidget)
        self.textBC.setObjectName(u"textBC")

        self.gridLayout_2.addWidget(self.textBC, 0, 3, 1, 1)

        self.linhaA = QLineEdit(self.centralwidget)
        self.linhaA.setObjectName(u"linhaA")
        self.linhaA.setMinimumSize(QSize(30, 10))
        self.linhaA.setMaximumSize(QSize(50, 20))

        self.gridLayout_2.addWidget(self.linhaA, 0, 0, 1, 1)

        self.textAB = QLabel(self.centralwidget)
        self.textAB.setObjectName(u"textAB")
        self.textAB.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.textAB, 0, 1, 1, 1)


        self.gridLayout_3.addLayout(self.gridLayout_2, 1, 0, 1, 1)

        self.gridLayout = QGridLayout()
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.gridLayout.setContentsMargins(10, 0, 10, 0)
        self.botao7 = QPushButton(self.centralwidget)
        self.botao7.setObjectName(u"botao7")
        self.botao7.setMinimumSize(QSize(50, 40))
        self.botao7.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botao7, 2, 0, 1, 1)

        self.botao4 = QPushButton(self.centralwidget)
        self.botao4.setObjectName(u"botao4")
        self.botao4.setMinimumSize(QSize(50, 40))
        self.botao4.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botao4, 1, 0, 1, 1)

        self.botao0 = QPushButton(self.centralwidget)
        self.botao0.setObjectName(u"botao0")
        self.botao0.setMinimumSize(QSize(50, 40))
        self.botao0.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botao0, 3, 1, 1, 1)

        self.botao8 = QPushButton(self.centralwidget)
        self.botao8.setObjectName(u"botao8")
        self.botao8.setMinimumSize(QSize(50, 40))
        self.botao8.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botao8, 2, 1, 1, 1)

        self.botao5 = QPushButton(self.centralwidget)
        self.botao5.setObjectName(u"botao5")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.botao5.sizePolicy().hasHeightForWidth())
        self.botao5.setSizePolicy(sizePolicy)
        self.botao5.setMinimumSize(QSize(50, 40))
        self.botao5.setMaximumSize(QSize(50, 50))
        font = QFont()
        font.setPointSize(9)
        font.setBold(True)
        self.botao5.setFont(font)

        self.gridLayout.addWidget(self.botao5, 1, 1, 1, 1)

        self.botao6 = QPushButton(self.centralwidget)
        self.botao6.setObjectName(u"botao6")
        self.botao6.setMinimumSize(QSize(50, 40))
        self.botao6.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botao6, 1, 2, 1, 1)

        self.botao1 = QPushButton(self.centralwidget)
        self.botao1.setObjectName(u"botao1")
        self.botao1.setMinimumSize(QSize(50, 40))
        self.botao1.setMaximumSize(QSize(50, 50))
        self.botao1.setStyleSheet(u"color:rgb(0, 255, 255)")

        self.gridLayout.addWidget(self.botao1, 0, 0, 1, 1)

        self.botao9 = QPushButton(self.centralwidget)
        self.botao9.setObjectName(u"botao9")
        self.botao9.setMinimumSize(QSize(50, 40))
        self.botao9.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botao9, 2, 2, 1, 1)

        self.botao2 = QPushButton(self.centralwidget)
        self.botao2.setObjectName(u"botao2")
        self.botao2.setMinimumSize(QSize(50, 40))
        self.botao2.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botao2, 0, 1, 1, 1)

        self.botaoMenos = QPushButton(self.centralwidget)
        self.botaoMenos.setObjectName(u"botaoMenos")
        self.botaoMenos.setMinimumSize(QSize(50, 40))
        self.botaoMenos.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botaoMenos, 2, 3, 1, 1)

        self.botaoPlus = QPushButton(self.centralwidget)
        self.botaoPlus.setObjectName(u"botaoPlus")
        self.botaoPlus.setMinimumSize(QSize(50, 40))
        self.botaoPlus.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botaoPlus, 1, 3, 1, 1)

        self.botaoIgual = QPushButton(self.centralwidget)
        self.botaoIgual.setObjectName(u"botaoIgual")
        self.botaoIgual.setMinimumSize(QSize(50, 40))
        self.botaoIgual.setMaximumSize(QSize(50, 50))
        self.botaoIgual.setStyleSheet(u"QPushButton{\n"
"	color:rgb(62, 171, 255);\n"
"	background-color:rgb(0, 170, 0)\n"
"}")

        self.gridLayout.addWidget(self.botaoIgual, 3, 3, 1, 1)

        self.botaonega = QPushButton(self.centralwidget)
        self.botaonega.setObjectName(u"botaonega")
        self.botaonega.setMinimumSize(QSize(50, 40))
        self.botaonega.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botaonega, 3, 0, 1, 1)

        self.botaodelete = QPushButton(self.centralwidget)
        self.botaodelete.setObjectName(u"botaodelete")
        self.botaodelete.setMinimumSize(QSize(50, 40))
        self.botaodelete.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botaodelete, 0, 3, 1, 1)

        self.botao3 = QPushButton(self.centralwidget)
        self.botao3.setObjectName(u"botao3")
        self.botao3.setMinimumSize(QSize(50, 40))
        self.botao3.setMaximumSize(QSize(50, 50))
        self.botao3.setStyleSheet(u"background-color:rgb(85, 255, 0);\n"
"color:rgb(0, 0, 0)")

        self.gridLayout.addWidget(self.botao3, 0, 2, 1, 1)

        self.botaolimpar = QPushButton(self.centralwidget)
        self.botaolimpar.setObjectName(u"botaolimpar")
        self.botaolimpar.setMinimumSize(QSize(50, 40))
        self.botaolimpar.setMaximumSize(QSize(50, 50))

        self.gridLayout.addWidget(self.botaolimpar, 3, 2, 1, 1)


        self.gridLayout_3.addLayout(self.gridLayout, 2, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionhistorico.setText(QCoreApplication.translate("MainWindow", u"historico", None))
        self.resolt.setText(QCoreApplication.translate("MainWindow", u"=result", None))
        self.textBC.setText(QCoreApplication.translate("MainWindow", u"+/-", None))
        self.textAB.setText(QCoreApplication.translate("MainWindow", u"+/-", None))
        self.botao7.setText(QCoreApplication.translate("MainWindow", u"7", None))
        self.botao4.setText(QCoreApplication.translate("MainWindow", u"4", None))
        self.botao0.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.botao8.setText(QCoreApplication.translate("MainWindow", u"8", None))
        self.botao5.setText(QCoreApplication.translate("MainWindow", u"5", None))
        self.botao6.setText(QCoreApplication.translate("MainWindow", u"6", None))
        self.botao1.setText(QCoreApplication.translate("MainWindow", u"1", None))
        self.botao9.setText(QCoreApplication.translate("MainWindow", u"9", None))
        self.botao2.setText(QCoreApplication.translate("MainWindow", u"2", None))
        self.botaoMenos.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.botaoPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.botaoIgual.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.botaonega.setText(QCoreApplication.translate("MainWindow", u"N", None))
        self.botaodelete.setText(QCoreApplication.translate("MainWindow", u"\u25c0", None))
        self.botao3.setText(QCoreApplication.translate("MainWindow", u"3", None))
        self.botaolimpar.setText(QCoreApplication.translate("MainWindow", u"C", None))
    # retranslateUi

