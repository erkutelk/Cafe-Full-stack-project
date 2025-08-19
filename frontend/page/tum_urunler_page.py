import json
from PyQt5 import QtWidgets

import requests
class SecondWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ürünler")
        self.setGeometry(500, 500, 500, 00)
        self.test_get()

    
    def test_get(self):
        url = 'http://127.0.0.1:8000/api/list/'
        response = requests.get(url)
        data = response.json()
        y=40
        for a in data:
            self.isim_label=QtWidgets.QLabel(f'Ürün ismi{a['isim']}',self)
            group_layout = QtWidgets.QVBoxLayout()
            self.isim_label.move(y,50)

            self.fiyat_label=QtWidgets.QLabel(f'Fiyat: {a['fiyat']}',self)
            group_layout.addWidget(self.fiyat_label)
            self.fiyat_label.move(y,150)

            self.resim_label=QtWidgets.QLabel(f'Resim{a['resim']}',self)
            self.resim_label.move(y,250)

            b=a['kategori']
            self.kategori=QtWidgets.QLabel(f'Kategori: {b['kategoriName']}',self)
            self.kategori.move(y,350)
            self.tarih_label=QtWidgets.QLabel(a['tarih'],self)
            self.tarih_label.move(y,450)

    
        
if __name__=='__main__':
    app=QtWidgets.QApplication([])
    window=SecondWindow()
    window.show()
    app.exec_()