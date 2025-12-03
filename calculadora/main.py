from mainwinodw.uip import Ui_MainWindow
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget
import sys

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()

        self.setupUi(self)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()


    window.show()
    app.exec()