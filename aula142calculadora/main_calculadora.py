import math
from PySide6.QtWidgets import (QLabel, QWidget, QVBoxLayout, QMessageBox,
QMainWindow, QLineEdit, QPushButton, QGridLayout)
from PySide6.QtGui import QKeyEvent
from PySide6.QtCore import Qt, Signal
from variaveis import *
import qdarkstyle


class MainWindow(QMainWindow):
    def __init__(self, parent: QWidget | None = None, *args, **kwargs) -> None:
        super().__init__(parent, *args, **kwargs)
        self.cw = QWidget()
        self.vLayout = QVBoxLayout()

        self.cw.setLayout(self.vLayout)
        self.setCentralWidget(self.cw)
        self.setWindowTitle('CALCULADORA')
    
    def adjustFixedSize(self):
        self.adjustSize()
        self.setFixedSize(self.width(), self.height())
    
    def addTexVlayout(self, widget: QWidget):
        self.vLayout.addWidget(widget)

    def fazerMsgCaixa(self):
        return QMessageBox(self)

class Display(QLineEdit):
    eqEnter = Signal()
    eqDelete = Signal()
    eqEsc = Signal()
    eqNagetive = Signal()
    eqOperator = Signal(str)
    eqPressed = Signal(str)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._confSytle()

    def _confSytle(self):
        self.setStyleSheet(f'font-size: {BIG_FONT_SIZE}px;')
        self.setMinimumHeight(BIG_FONT_SIZE * 2)
        self.setMinimumWidth(MINIMUM_WIDTH)
        self.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.setTextMargins(*[TEXT_MARGIN - 10 for _ in range(4)])

    def keyPressEvent(self, event: QKeyEvent):
        text = event.text().strip()
        key = event.key()
        KEYS = Qt.Key


        isEnter = key in [KEYS.Key_Enter, KEYS.Key_Return, KEYS.Key_Equal]
        isDelete = key in [KEYS.Key_Backspace, KEYS.Key_Delete, KEYS.Key_D]
        isEsc = key in [KEYS.Key_Escape, KEYS.Key_C,]
        isOperator = key in [KEYS.Key_Plus, KEYS.Key_Minus, KEYS.Key_Slash, 
                        KEYS.Key_Asterisk, KEYS.Key_P]
        isNagetive = key in [KEYS.Key_N]


        if isEnter:
            self.eqEnter.emit()
            return event.ignore()

        if isDelete:
            self.eqDelete.emit()
            return event.ignore()

        if isEsc:
            self.eqEsc.emit()
            return event.ignore()

        if isNagetive:
            self.eqNagetive.emit()
            return event.ignore()

        if isOperator:
            if text.lower() == 'p':
                text = '^'
            self.eqOperator.emit(text)
            return event.ignore()


        if isEmpty(text):
            return event.ignore()
        
        if isN2UmDot(text):
            self.eqPressed.emit(text)
            return event.ignore()

class Info(QLabel):
    def __init__(self, text: str, parent : QWidget | None = None):
        super().__init__(text, parent)
        self.confStyle()
 
    def confStyle(self):
        self.setStyleSheet(f'font-size: {SMALL_FONT_SIZE}px;')
        self.setAlignment(Qt.AlignmentFlag.AlignRight)


class Button(QPushButton):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configStyle()

    def configStyle(self):
        font = self.font()
        font.setPixelSize(MEDIUM_FONT_SIZE)
        self.setFont(font)
        self.setMinimumSize(75, 75)


class Grid(QGridLayout):
    def __init__(self, display: Display,info: Info , window: MainWindow , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.display = display
        self.info = info
        self.window = window
        self._equation = ''
        self.equacaoparadicionar = 'SUA CONTA'
        
        
        self._left = None
        self._right = None
        self._op = None
        self.equation = self.equacaoparadicionar
        self._grid_mask = [
             ['C', '◀', '^', '/'],
             ['7', '8', '9', '*'],
             ['4', '5', '6', '-'],
             ['1', '2', '3', '+'],
             ['N', '0', '.', '='],
         ]
        self._criarGrade()

    @property
    def equation(self):
        return self._equation

    @equation.setter
    def equation(self, value):
        self._equation = value
        self.info.setText(value)

    def _criarGrade(self):
        self.display.eqEnter.connect(self.resolucao)
        self.display.eqDelete.connect(self._backsapace)
        self.display.eqPressed.connect(self.acaoButao)
        self.display.eqEsc.connect(self._limpar)
        self.display.eqNagetive.connect(self._numeroConvertido)
        self.display.eqOperator.connect(self._operacaoCalculada)

        for row_number, row_data in enumerate(self._grid_mask):
            for colum_number, button_text in enumerate(row_data):
                buttton = Button(button_text)
                
                if not isNUmDot(button_text) and not isEmpty(button_text):
                    buttton.setProperty('cssClass', 'specialButton') #parte especial
                    self._configuracaoSpecialButton(buttton)

                self.addWidget(buttton, row_number, colum_number)
                buttomslot = self.criarAtraso(self.acaoButao, button_text)
                self._connectarButton(buttton, buttomslot)
    
    def _connectarButton(self, butao, acao):
        butao.clicked.connect(acao)

    def criarAtraso(self, func, *args, **kwargs):
        def realSlot():
            func(*args, **kwargs)
        return realSlot

    def acaoButao(self, texto):
        displayValidado = self.display.text() + texto

        if not eValido(displayValidado):
            return

        self.display.insert(texto)
        self.display.setFocus()

    def  _configuracaoSpecialButton(self, button):
        text = button.text()

        if text == 'C':
            self._connectarButton(button, self._limpar)

        if text in '+-/*^':
            self._connectarButton(
                button, 
                self.criarAtraso(self._operacaoCalculada, text)
                                  )
        
        if text == '=':
            self._connectarButton(
                button, 
                self.criarAtraso(self.resolucao)
                                  )
                
        if text in '◀':
            self._connectarButton(button, self.display.backspace)
        
        if text == 'N':
            self._connectarButton(button, self._numeroConvertido)


    def _numeroConvertido(self):
        displayText = self.display.text()
        
        if not eValido(displayText):
            return

        num = float(displayText) * -1

        novoNumero = NumItero(num)

        self.display.setText(str(novoNumero))

    def _limpar(self):
        self._left = None
        self._right = None
        self._op = None
        self.equation = self.equacaoparadicionar
        self.display.clear()
        self.display.setFocus()


    def _operacaoCalculada(self, texto):
        textoDisplay = self.display.text()
        self.display.clear()
        self.display.setFocus()


        if not eValido(textoDisplay) and self._left is None:
            return

        if self._left is None:
            self._left = NumItero(float(textoDisplay)) 

        self._op = texto
        self.equation = f'{self._left} {self._op} ??'

    def resolucao(self):
        textoDisplay = self.display.text()

        try:
            self._right = NumItero(float(textoDisplay))
            self.equation = f'{self._left} {self._op} {self._right}'
            result = 'error'
            if '^' in self.equation:
                result = math.pow(self._left, self._right)
                self.display.clear()
                self.info.setText(f'{self.equation} = {result}')
            else:
                result = eval(self.equation)
                self.display.clear()
                self.info.setText(f'{self.equation} = {result}')
        except ZeroDivisionError:
            self._mostraError(result)
            self.info.setText(f'{self.equation} = {result}')
            self._limpar()
        except OverflowError:
            self._mostraInfor('numero ENORME')
            self.info.setText(f'{result}')
            self._limpar()
        except (ValueError, SyntaxError):
            self._mostraError('não tem NUMERO')
            result = 'error'

         

        self._left = result
        self._right = None
        self.display.setFocus()

        if self._left == 'error':
            self._left = None
        
    def _backsapace(self):
        self.display.backspace()
        self.display.setFocus()

    def _mostraInfor(self, text):
        msgCaixa = self.window.fazerMsgCaixa()
        msgCaixa.setText(text)
        msgCaixa.setIcon(msgCaixa.Icon.Information)
        msgCaixa.exec()


    def _mostraError(self, text):
        msgCaixa = self.window.fazerMsgCaixa()
        msgCaixa.setText(text)
        msgCaixa.setIcon(msgCaixa.Icon.Warning)
        msgCaixa.exec()

# ISTILO DA CALCULADORA

css = """
    QWidgets {
        background-color: #26486B;
        color: #60798B ;
    }
"""
qss = f"""
    QPushButton[cssClass="specialButton"] {{
        color: #fff;
        background: {PRIMARY_COLOR};
        border-radius: 5px;
    }}
    QPushButton[cssClass="specialButton"]:hover {{
        color: #fff;
        background: {DARKER_PRIMARY_COLOR};
    }}
    QPushButton[cssClass="specialButton"]:pressed {{
        color: #fff;
        background: {DARKEST_PRIMARY_COLOR};
    }}
"""

def setupTheme(app):
    app.setStyleSheet(qdarkstyle.load_stylesheet())
    app.setStyleSheet(app.styleSheet() + css + qss)