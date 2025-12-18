from mainwinodw.uip import Ui_MainWindow
from PySide6.QtWidgets import (QApplication, QMainWindow,
    QWidget, QPushButton, QLineEdit)
from PySide6.QtCore import QEvent, QObject, Signal
from PySide6.QtGui import QKeyEvent, Qt
import sys
from math import sqrt
from funcoes import *
from sql import *

class FiltraLine(QObject):
    delete = Signal()
    plusmenos = Signal(str)
    equal = Signal()

    def __init__(self, parent = None):
        super().__init__(parent)

    def eventFilter(self, watched, event:QKeyEvent):
        if QEvent.type(event) == QEvent.KeyPress:
            key = event.key()
            text = event.text().strip()

            if key == Qt.Key.Key_Backspace:
                self.delete.emit()
                return True

            if key in (Qt.Key_Plus, Qt.Key.Key_Minus):
                self.plusmenos.emit(text)
                return True

            if key in (Qt.Key.Key_Equal, Qt.Key.Key_Enter, Qt.Key.Key_Return):
                self.equal.emit()
                return True


            if not isNumb(text):
                return True


        return super().eventFilter(watched, event)

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.filtrar = FiltraLine()

        self.setupUi(self)
    
        self.botaoPressionado()

        self.linhafocada : QLineEdit = None
        self.list_lineEdit()


    def list_lineEdit(self):
        lista = [self.linhaA, self.linhaB, self.linhaC]
        for ln in lista:
            ln.mousePressEvent = self.analisando(ln)

    def analisando(self, linhaEdit:QLineEdit):
        def evento(event):
            self.linhafocada = linhaEdit
            self.linhafocada.installEventFilter(self.filtrar)
            QLineEdit.mousePressEvent(linhaEdit, event)
        return evento

    def botaoPressionado(self):
        self.filtrar.delete.connect(self.delete)
        self.filtrar.plusmenos.connect(self.plusOuNao)
        self.filtrar.equal.connect(self.bhaskara)
        
        lista_botao = [
            [self.botao0, self.botao1, self.botao2, self.botao3,
             self.botao4, self.botao5, self.botao6, self.botao7,
             self.botao8, self.botao9],
            [self.botaoMenos, self.botaoPlus,
             self.botaoIgual, self.botaolimpar,
             self.botaodelete, self.botaonega ]
            ]

        for num, lista in enumerate(lista_botao):
            for numer, botao in enumerate(lista):
                if not num == 0 :
                    self._acaoEspecial(botao)

                botan = self._criarAtraso(self.acaoBotao, botao.text())
                self._connectarBotao(botao, botan)

    def _connectarBotao(self, bota, acao):
        bota.clicked.connect(acao)

    def _criarAtraso(self, func, *args, **kwargs): 
        def _realSlots():
            func(*args, **kwargs)
        return _realSlots

# FUNCAO PARA OS BOTOES ESPECIALS(+-◀=N)
    def _acaoEspecial(self, bota:QPushButton):
        botao = bota.text()

        if botao in "+-":
            atraso = self._criarAtraso(self.plusOuNao, botao)
            self._connectarBotao(bota, atraso)
        
        elif botao == "◀":
            atraso = self._criarAtraso(self.delete)
            self._connectarBotao(bota ,atraso)
        
        elif botao == "N":
            atraso = self._criarAtraso(self.negar)
            self._connectarBotao(bota, atraso)

        elif botao == "C":
            atraso = self._criarAtraso(self.limpar)
            self._connectarBotao(bota, atraso)

        elif botao == "=":
            atraso = self._criarAtraso(self.bhaskara)
            self._connectarBotao(bota, atraso)
        
        
#   ACÕES REAIS DOS BOTOES
    def acaoBotao(self, botao:str):
        if self.linhafocada is not None:
            textolinha = self.linhafocada.text() + botao
            
            if not eValido(textolinha):
                return    

            self.linhafocada.insert(botao)
            self.linhafocada.setFocus()
     
    def plusOuNao(self, text):
        if self.linhafocada is not None:
            self.linhafocada.setFocus()
            if self.linhaA.hasFocus():
                self.textAB.setText(text)
            if self.linhaB.hasFocus():
                self.textBC.setText(text)

    def delete(self):
        if self.linhafocada is not None:
            self.linhafocada.backspace()

    def negar(self):
        if self.linhafocada is not None:            
            text = self.linhafocada.text()
            try:
                if text[0] != '-':
                    text = '-' + text
                    self.linhafocada.setText(text)
                return
            except:
                return

    def limpar(self):
        if self.linhafocada is not None:
            text = [self.linhaA, self.linhaB, self.linhaC]
            for af in text:
                af.clear()

    # botão de resolver

    @property
    def b(self):
        return self._b

    @b.setter
    def b(self, value):
        if self.textAB.text() in '-':
            self._b = -(value)
        else:
            self._b = value

    @property
    def c(self):
        return self._c

    @c.setter
    def c(self, value):
        if self.textBC.text() in '-':
            self._c = -(value)
        else:
            self._c = value


    def bhaskara(self):
        try:
            self.a = int(self.linhaA.text())
            self.b = int(self.linhaB.text())
            self.c = int(self.linhaC.text())
        except:
            self.a = 0
            self.b = 0
            self.c = 0


        delta = -(4* self.a * self.c)
        try:
            raiz = sqrt(self.b**2 - delta)
            resulN = (-self.b - raiz)/(self.a*2)
            resulP = (-self.b + raiz)/(self.a*2)
            inserindo(self.a, self.b, self.c)
            self.resolt.setText(f'{resulN:.2f}  {resulP:.2f}')
        except ValueError:
            self.resolt.setText('FALHA')
            return
        except ZeroDivisionError:
            inserindo(self.a, self.b, self.c)
            self.resolt.setText('Falha')
            return
        
        
# ABRINDO APP
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()


    window.show()
    app.exec()
