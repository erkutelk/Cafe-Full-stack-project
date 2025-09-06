import sys
import os
from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtGui import QPixmap
import requests

class Stok_Guncelle(QtWidgets.QWidget):
    PENCERE_ISMI = 'Ürün Güncelle'
    PENCERE_BOYUT = (600, 100, 500, 650)

    def __init__(self, item, parent=None):
        super().__init__(parent)

        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        self.setStyleSheet("background-color: #f8f9fa; font-family: 'Segoe UI';")
        self.setWindowFlags(QtCore.Qt.Window | QtCore.Qt.WindowCloseButtonHint)
        self.setFixedSize(500, 650)

        self.item = item
        self.resim_path = None
        self.urunGuncelleme()
        self.UrunGet(item)

    
    def urunGuncelleme(self):
        self.urun_label = QtWidgets.QLabel('Stok', self)
        self.urun_label.setGeometry(20, 20, 60, 30)

        self.stok_input = QtWidgets.QTextEdit(self)
        self.stok_input.setGeometry(20, 90, 150, 30)


        self.uyari_stok_label = QtWidgets.QLabel('Uyarı Stok', self)
        self.urun_label.setGeometry(20, 160, 60, 30)

        self.uyari_stok_input = QtWidgets.QTextEdit(self)
        self.uyari_stok_input.setGeometry(20, 220, 150, 30)

    def UrunGet(self,item):
        service=StokTakipGuncelleService()
        print(service.stok_get(item))


class StokTakipGuncelleService:
    BASE_URL='http://127.0.0.1:8000'
    def stok_get(self,id):
        url=f'{self.BASE_URL}/stok-get/{id}'
        response=requests.get(url)
        return response.json()
    
    def stok_guncelle(self,id):
        url=f'{self.BASE_URL}/stok-guncelle/{id}'
        data={
            "Stok":100,
            "Uyari_Stok":5
        }
        response=requests.put(url=url,json=data)
        return response.json()

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Stok_Guncelle()
    window.show()
    sys.exit(app.exec_())
