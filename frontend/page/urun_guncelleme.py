import sys
import requests
from PyQt5 import QtWidgets, QtCore

class urunGuncelleme(QtWidgets.QWidget):
    def __init__(self,item,parent=None):
        super().__init__(parent)
        print('Sayfaya geçti',item)
        self.setWindowTitle("Ürünler")
        self.setGeometry(600, 100, 800, 600)
        self.get_urunler(item)

    def get_urunler(self,text):
        url=f'http://127.0.0.1:8000/api/menu/{text}'
        response=requests.get(url)
        deger=response.json()
        self.isim=QtWidgets.QLabel(f'{deger["isim"]}',self)
        self.fiyat=QtWidgets.QLabel(f'{deger["fiyat"]}',self)
        self.kategori=QtWidgets.QLabel(f'{deger["kategori"]}',self)
        self.id=QtWidgets.QLabel(f'{deger["id"]}',self)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = urunGuncelleme(None)
    window.show()
    sys.exit(app.exec_())
