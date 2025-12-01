# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(398, 301)
        self.botao1 = QPushButton(Form)
        self.botao1.setObjectName(u"botao1")
        self.botao1.setGeometry(QRect(50, 230, 79, 24))
        self.botao2 = QPushButton(Form)
        self.botao2.setObjectName(u"botao2")
        self.botao2.setGeometry(QRect(260, 230, 79, 24))
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(120, 30, 181, 51))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(12)
        self.label.setFont(font)
        self.lineEdit = QLineEdit(Form)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setGeometry(QRect(50, 150, 113, 21))
        self.lineEdit_2 = QLineEdit(Form)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setGeometry(QRect(260, 150, 113, 21))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.botao1.setText(QCoreApplication.translate("Form", u"OK", None))
        self.botao2.setText(QCoreApplication.translate("Form", u"SAIR", None))
        self.label.setText(QCoreApplication.translate("Form", u"INTEGRANDO COM BD", None))
#if QT_CONFIG(accessibility)
        self.lineEdit.setAccessibleName("")
#endif // QT_CONFIG(accessibility)
        self.lineEdit.setText("")
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("Form", u"Name", None))
        self.lineEdit_2.setText("")
        self.lineEdit_2.setPlaceholderText(QCoreApplication.translate("Form", u"idade", None))
    # retranslateUi

