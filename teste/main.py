import sqlite3
from pathlib import Path
from window.ui import Ui_Form
from PySide6.QtWidgets import QApplication, QWidget, QLineEdit
from PySide6.QtCore import QObject, QEvent, Qt
from PySide6.QtGui import QKeyEvent
from PySide6.QtCore import Signal
from variaveis import *
import sys


CAMINHO = Path(__file__).parent
PASTA = "sql/mysql.sql"
FILENAME = CAMINHO/PASTA

def misql(name, idade):
    sql = (
        'INSERT INTO Dados '
        '(Name, Idade) '
        'VALUES '
        '(?, ?)'
        )


    # con = sqlite3.Connection(FILENAME)
    con = sqlite3.connect(FILENAME)
    curso = con.cursor()

    curso.execute(sql, (name, idade))
    con.commit()
            
    curso.close()
    con.close()






class FiltrarKeys(QObject):
    Print1 = Signal()
    Deletar = Signal()


    def __init__(self, /, parent =None):
        super().__init__(parent)


    def eventFilter(self, watched, event:QKeyEvent):
        if QEvent.type(event) == QEvent.KeyPress:
            key = event.key()
            test = event.text().strip()

            if key == Qt.Key.Key_Return or key == Qt.Key.Key_Enter:
                self.Print1.emit()
                return True

            if key == Qt.Key.Key_Backspace :
                self.Deletar.emit()
                return True


            if not isLetra(test):
                print('event bloqueado')
                return True

        return super().eventFilter(watched, event)



class FiltrarKeys2(QObject):
    Print2 = Signal()
    Deletar = Signal()

    def __init__(self, parent =None):
        super().__init__(parent)


    def eventFilter(self, watched, event:QKeyEvent):
        if QEvent.type(event) == QEvent.KeyPress:
            key = event.key()
            test = event.text().strip()
                
            if key == Qt.Key.Key_Return or key == Qt.Key.Key_Enter:
                self.Print2.emit()
                return True


            if key == Qt.Key.Key_Backspace :
                self.Deletar.emit()
                return True

            if not isNumero(test):
                print('event bloqueado')
                return True

        return super().eventFilter(watched, event)


class Widg(QWidget, Ui_Form):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        self.linhafocada = None
        self.sera()


        self.filter = FiltrarKeys()
        self.filter2 = FiltrarKeys2()

        self.lineEdit.installEventFilter(self.filter)
        self.lineEdit_2.installEventFilter(self.filter2)

        self.botao1.clicked.connect(self.acao_botao)


        self.filter2.Print2.connect(self.acao_botao)
        self.filter.Print1.connect(self.acao_botao)
        
        self.filter.Deletar.connect(self.backspace)



    def acao_botao(self):

        linha_1 = self.lineEdit.text()
        linha_2 = self.lineEdit_2.text()

        misql(linha_1, linha_2)
        print(linha_1, linha_2)

    def backspace(self):
        self.linhafocada.backspace()


    def sera(self):
        lista = [self.lineEdit, self.lineEdit_2]
        for le in lista:
            le.mousePressEvent = self.analisando(le)

    def analisando(self, line_edit):
        def evento(event):
            self.linhafocada = line_edit

            QLineEdit.mousePressEvent(line_edit, event)


        return evento


if __name__ == "__main__":
    app = QApplication(sys.argv)
    widgets = Widg()

    widgets.show()
    app.exec()