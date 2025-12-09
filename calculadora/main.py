from mainwinodw.uip import Ui_MainWindow
from PySide6.QtWidgets import (QApplication, QMainWindow, 
    QWidget, QPushButton, QLineEdit)
import sys
from funcoes import *


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()

        self.setupUi(self)
    
        self.botaoPressionado()

        self.linhafocada = None
        self.list_lineEdit()


    def list_lineEdit(self):
        lista = [self.linhaA, self.linhaB, self.linhaC]
        for ln in lista:
            ln.mousePressEvent = self.analisando(ln)

    def analisando(self, linhaEdit:QLineEdit):
        def evento(event):
            self.linhafocada = linhaEdit
            
            QLineEdit.mousePressEvent(linhaEdit, event)
        return evento

    def botaoPressionado(self):
        lista_botao = [
            [self.botao0, self.botao1, self.botao2, self.botao3,
             self.botao4, self.botao5, self.botao6, self.botao7,
             self.botao8, self.botao9],
            [self.botaoMenos, self.botaoPlus,
             self.botaoIgual, self.botaoPonto,
             self.botaodelete, self.botaonega ]
            ]

        for num, lista in enumerate(lista_botao):
            for numer, botao in enumerate(lista):
                if not num == 0 :
                    lotra = self._criarAtraso(self.plusOuNao)
                    self._connectarBotao(botao, lotra)
                
                botan = self._criarAtraso(self.acaoBotao, botao.text())
                self._connectarBotao(botao, botan)

    def _connectarBotao(self, bota, acao):
        bota.clicked.connect(acao)

    def _criarAtraso(self, func, *args, **kwargs): 
        def _realSlots():
            func(*args, **kwargs)
        return _realSlots

    def acaoBotao(self, botao:str):
        if not isNumb(botao):
            return    

        print('numero', botao)
            
     
    def plusOuNao(self):
        if self.linhafocada is not None:
            self.linhafocada.setFocus()
            if self.linhaA.hasFocus():
                self.textAB.setText('+')

            if self.linhaB.hasFocus():
                self.textBC.setText('-')


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()


    window.show()
    app.exec()