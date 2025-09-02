import sys
from PyQt5 import QtWidgets, QtCore
import requests

class OncekiSiparisler(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Önceki Siparişler")
        self.resize(1200, 700)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = OncekiSiparisler()
    window.show()
    sys.exit(app.exec_())
