import sys
import requests
from PyQt5 import QtWidgets, QtCore

class SecondWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Ürünler")
        self.setGeometry(600, 100, 800, 600)
        self.layout = QtWidgets.QVBoxLayout()
        self.setLayout(self.layout)

        # Arama text
        self.arama = QtWidgets.QLineEdit(self)
        self.arama.setGeometry(10, 50, 500, 40) 

        # Ara Button
        self.arama_btn = QtWidgets.QPushButton("Ara", self)
        self.arama_btn.setGeometry(520, 50, 100, 40)
        self.arama_btn.clicked.connect(self.SearchGetData)

        # Yukarıdaki boşluk
        spacer = QtWidgets.QSpacerItem(20, 100, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Fixed)
        self.layout.addItem(spacer)

        self.table = QtWidgets.QTableWidget()
        self.layout.addWidget(self.table)
        self.table.cellDoubleClicked.connect(self.showDetail)
        self.load_data()

    def load_data(self, search=None):
        try:
            if search:
                url = f'http://127.0.0.1:8000/api/search/{search}'
            else:
                url = 'http://127.0.0.1:8000/api/list/'

            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.RequestException as e:
            QtWidgets.QMessageBox.warning(self, "Hata", f"Veri alınamadı: {e}")
            return

        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID","Ürün İsmi", "Fiyat", "Resim", "Kategori", "Tarih","Durum"])
        self.table.setRowCount(len(data))
        self.data=data
        for row, item in enumerate(data):
            self.table.setItem(row, 0, QtWidgets.QTableWidgetItem(str(item.get('id', ''))))
            self.table.setItem(row, 1, QtWidgets.QTableWidgetItem(item.get('isim', '')))
            self.table.setItem(row, 2, QtWidgets.QTableWidgetItem(str(item.get('fiyat', ''))))
            self.table.setItem(row, 3, QtWidgets.QTableWidgetItem(item.get('resim', '')))
            kategori = item.get('kategori', {}).get('kategoriName', '')
            self.table.setItem(row, 4, QtWidgets.QTableWidgetItem(kategori))
            self.table.setItem(row, 5, QtWidgets.QTableWidgetItem(item.get('tarih', '')))
            if item.get('durum','')==True:
                self.table.setItem(row, 6, QtWidgets.QTableWidgetItem('🟩'))
            else:
                self.table.setItem(row, 6, QtWidgets.QTableWidgetItem('🟥'))

        self.table.resizeColumnsToContents()
        self.table.resizeRowsToContents()
        self.table.horizontalHeader().setStretchLastSection(True)
    
    # Arama kısmına değer girildiğinde çalışacak değer
    def SearchGetData(self):
        deger = self.arama.text().strip()
        self.load_data(search=deger)


    def showDetail(self,row,column):
        from page.urun_guncelleme import urunGuncelleme
        """Çift tıklandığında id değerini almak"""
        id_item = self.table.item(row, 0)
        if id_item:
            id_value = id_item.text()
            print("Seçilen ID:", id_value)
            self.deger=urunGuncelleme(id_value)
            self.deger.show()

            
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = SecondWindow()
    window.show()
    sys.exit(app.exec_())
