import sys
from PySide6.QtGui import QIcon
from main_calculadora import Info, MainWindow, Display, setupTheme, Grid
from PySide6.QtWidgets import QApplication
from variaveis import ICON

if __name__ == '__main__':
    app = QApplication(sys.argv)
    windows = MainWindow()
 
    icon = QIcon(str(ICON))
    windows.setWindowIcon(icon)
    app.setWindowIcon(icon)
    
    setupTheme(app)

    info = Info('')
    windows.addTexVlayout(info)

    display = Display()
    windows.addTexVlayout(display)

    buttongrid = Grid(display, info, windows)
    windows.vLayout.addLayout(buttongrid)

    windows.adjustFixedSize()

    windows.show()
    app.exec()