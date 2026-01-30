from PySide6.QtWidgets import QMainWindow, QTextEdit, QApplication
from PySide6.QtCore import QObject, QEvent
from PySide6.QtGui import QKeyEvent
import sys

class MainWindow(QMainWindow):

    def __init__(self):

        self.textEdit = QTextEdit()
        self.textEdit.installEventFilter(self.eventFilter)

    def eventFilter(self, obj: QObject,event: QEvent):

        if obj == self.textEdit:
            if event.type() == QEvent.Type.KeyPress:
                keyEvent = QKeyEvent(event)
                print("Ate key press", keyEvent.key())
                return True
            else:
                return False

        else:
            # pass the event on to the parent class
            return QMainWindow.eventFilter(obj, event)

app = QApplication(sys.argv)
janela = MainWindow()
janela.show()
app.exec()