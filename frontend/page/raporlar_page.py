import sys
import requests
from PyQt5 import QtWidgets, QtCore, QtGui

class SecondWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Raporlar")
        self.setGeometry(200, 100, 1600, 950)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = SecondWindow()
    window.show()
    sys.exit(app.exec_())