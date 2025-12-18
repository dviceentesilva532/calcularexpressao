import main_winodw as mw
import sys
from PySide6.QtGui import QIcon
from funcoes import *



app = mw.QApplication(sys.argv)
window = mw.MainWindow()

icon = QIcon(str(FILE))
window.setWindowIcon(icon)
app.setWindowIcon(icon)

window.show()
app.exec()