import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests
import datetime

class TedarikciDesigin(QtWidgets.QWidget):
    PENCERE_ISMI = 'Cafe Gider Takibi'
    PENCERE_BOYUT = (100, 100, 1200, 800)

    def __init__(self, item=None):
        super().__init__()
        self.servis=TedarikciServis()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        self.tedarikciler_desigin()

    def tedarikciler_desigin(self):
        print(self.servis.tedarikciler())



class TedarikciServis:
    def tedarikciler(self):
        url='http://127.0.0.1:8000/api/alinan-urun/list'
        response=requests.get(url=url)
        return response.json()

        


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = TedarikciDesigin()
    window.show()
    sys.exit(app.exec_())