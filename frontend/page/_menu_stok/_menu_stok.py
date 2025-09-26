import sys

import requests
try:
    from menu_stok_ds import Ui_MainWindow
except:
    from .menu_stok_ds import Ui_MainWindow
from PyQt5 import QtWidgets

class MenuStokHomePage(QtWidgets.QMainWindow):#Eğer sayfa açılıyorsa bunu kullanıoyruz eğer widget ise farklı bir modülü çağırıyoruz
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.servis = MenuStokServis()
        self.tablo = self.ui.tableWidget
        self.table_load()

        # Bileşenler
        self.tablo=self.ui.tableWidget

        self.table_load()
    def table_load(self):
        veri_listesi = self.servis.get()
        self.tablo.setColumnCount(5)
        self.tablo.setHorizontalHeaderLabels(['ID', 'Ürün İsmi', 'Fiyat', 'Stok', 'Uyarı Stok'])
        self.tablo.horizontalHeader().setStretchLastSection(True)
        self.tablo.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        self.tablo.setRowCount(len(veri_listesi))
        for satir_index, veri in enumerate(veri_listesi):
            self.tablo.setItem(satir_index, 0, QtWidgets.QTableWidgetItem(str(veri['id'])))
            self.tablo.setItem(satir_index, 1, QtWidgets.QTableWidgetItem(veri['Menu_Urun_ID']['isim']))
            self.tablo.setItem(satir_index, 2, QtWidgets.QTableWidgetItem(str(veri['Menu_Urun_ID']['fiyat'])))
            self.tablo.setItem(satir_index, 3, QtWidgets.QTableWidgetItem(str(veri['Stok'])))
            self.tablo.setItem(satir_index, 4, QtWidgets.QTableWidgetItem(str(veri['Uyari_Stok'])))
        

class MenuStokServis:
    def get(self):
        """Tüm ürünlerin stok bilgilerini getir"""
        url='http://127.0.0.1:8000/stok/'
        return requests.get(url=url).json()
    
    def stok_besten_dusuk(self):
        """Stok bilgileri beşten düşük ise onları getir"""
        url='http://127.0.0.1:8000/stok-besten-dusuk/'
        return requests.get(url=url).json()

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuStokHomePage()
    window.show()
    sys.exit(app.exec_())
