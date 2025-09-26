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

        # Bileşenler
        self.tablo=self.ui.tableWidget
        self.tablo_besten_dusuk=self.ui.tableWidget_2
        self.stok_biten_urunler_tablo=self.ui.tableWidget_3

        #Tablolar
        tum_stok_bilgileri_tablo=self._table_load(self.tablo, self.servis.get)
        stok_besten_dusuk_tablo=self._table_load(self.tablo_besten_dusuk, self.servis.stok_besten_dusuk)
        stok_biten_urunler_tablo=self._table_load(self.stok_biten_urunler_tablo, self.servis.stok_biten_urunler)


    def _table_load(self, tablo, servis_func):
        veri_listesi = servis_func()
        tablo.setColumnCount(5)
        tablo.setHorizontalHeaderLabels(['ID', 'Product Name', 'Price', 'Stock', 'Warning: Stock'])
        tablo.horizontalHeader().setStretchLastSection(True)
        tablo.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        tablo.setRowCount(len(veri_listesi))
        for satir_index, veri in enumerate(veri_listesi):
            tablo.setItem(satir_index, 0, QtWidgets.QTableWidgetItem(str(veri['id'])))
            tablo.setItem(satir_index, 1, QtWidgets.QTableWidgetItem(veri['Menu_Urun_ID']['isim']))
            tablo.setItem(satir_index, 2, QtWidgets.QTableWidgetItem(str(veri['Menu_Urun_ID']['fiyat'])))
            tablo.setItem(satir_index, 3, QtWidgets.QTableWidgetItem(str(veri['Stok'])))
            tablo.setItem(satir_index, 4, QtWidgets.QTableWidgetItem(str(veri['Uyari_Stok'])))

        tablo.setStyleSheet("""
            QHeaderView::section { font-size: 7pt; }
            QTableWidget { font-size: 7pt; }
        """)

    

class MenuStokServis:
    BASE_URL='http://127.0.0.1:8000'
    def get(self):
        '''Tüm stok bilgisi'''
        try:
            url=f'{self.BASE_URL}/stok/'
            return requests.get(url=url).json()
        except:
            print('Hata Meydana geldi')
            return[]
    
    def stok_besten_dusuk(self):
        """Stok bilgileri beşten düşük ise onları getir"""
        try:
            url=f'{self.BASE_URL}/stok-besten-dusuk/'
            return requests.get(url=url).json()
        except:
            print('Hata Meydana geldi')
            return[]
    
    def stok_biten_urunler(self):
        '''Stokları biten ürünler'''
        try:
            url=f'{self.BASE_URL}/stok-biten-urunler/'
            return requests.get(url=url).json()
        except:
            print('Hata Meydana geldi')
            return[]
        

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuStokHomePage()
    window.show()
    sys.exit(app.exec_())
