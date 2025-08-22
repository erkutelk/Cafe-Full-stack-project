import sys
import os
from PyQt5 import QtWidgets, QtCore,QtGui
from PyQt5.QtGui import QPixmap
import requests

class AlinanUrunler(QtWidgets.QWidget):
    PENCERE_ISMI=' '
    PENCERE_BOYUT=(600,100,800,600)

    def __init__(self, item=None):
        super().__init__()
        self.item = item
        print('Sayfaya geçti', self.item)

        self.setWindowTitle(f"{AlinanUrunler.PENCERE_ISMI}")
        self.setGeometry(*AlinanUrunler.PENCERE_BOYUT)
        self.label=QtWidgets.QLabel('İsim',self)
        self.label.move(400,400)
        self.buttonlar()

        print(self.AlinanUrunlerListesi())
        for a in self.AlinanUrunlerListesi():
            self.text=QtWidgets.QLabel(f'{a['isim']}')
            self.text.move(60,60)

    def buttonlar(self):
        self.ekle=QtWidgets.QPushButton('Ekle',self)
        self.ekle.setStyleSheet('background-color:#75b800; color:white;')
        self.ekle.move(20,20)

        self.sil_btn=QtWidgets.QPushButton('Sil',self)
        self.sil_btn.setStyleSheet('background-color:#fe0032; color:white;')
        self.sil_btn.move(120,20)

    def AlinanUrunlerListesi(self):
        url = 'http://127.0.0.1:8000/api/alinan-urun/urunler'
        response = requests.get(url)
        response = response.json()
        return response


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = AlinanUrunler()
    window.show()
    sys.exit(app.exec_())
