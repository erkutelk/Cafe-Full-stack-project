import sys
import requests
from PyQt5 import QtWidgets, QtCore, QtGui


class RaporlarApiServis:
    def Masalar(self):
        '''Toplam Masa Sayısı'''
        url='http://127.0.0.1:8000/masa-sayisi/'
        response=requests.get(url=url)
        return response.json()



class SecondWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Raporlar")
        self.setGeometry(200, 100, 1600, 950)
        self.Masa_sayilari()

    def Masa_sayilari(self):
        servis=RaporlarApiServis()
        masalar=servis.Masalar()
        y=0
        for a in masalar:
            masaID = QtWidgets.QLabel(f'MasaID:{str(a['id'])}', self)
            masaID.move(50,int(y))

            masaNumarası = QtWidgets.QLabel(f'Masa Numarası:{str(a['masaNumarası'])}', self)
            masaNumarası.move(120,int(y))

            masadurum = QtWidgets.QLabel(f'Durum:{str(a['durum'])}', self)
            masadurum.move(280,int(y))
            y+=35


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = SecondWindow()
    window.show()
    sys.exit(app.exec_())