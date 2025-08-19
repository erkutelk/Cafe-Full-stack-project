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
        self.arama=QtWidgets.QTextEdit(self)
        self.arama.setGeometry(10, 50, 500, 40) 


        # Ara Button
        self.arama_btn=QtWidgets.QPushButton("Ara",self)
        self.arama_btn.setGeometry(520, 50, 100, 40)

        self.arama_btn.clicked.connect(self.SearchGetData)

        # Yukardaki bosluk
        spacer = QtWidgets.QSpacerItem(20, 100, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Fixed)
        self.layout.addItem(spacer)

        self.table = QtWidgets.QTableWidget()
        self.layout.addWidget(self.table)

        self.load_data()

    def load_data(self):
        url = 'http://127.0.0.1:8000/api/list/'
        response = requests.get(url)
        data = response.json()

        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Ürün İsmi", "Fiyat", "Resim", "Kategori", "Tarih"])
        self.table.setRowCount(len(data))

        for row, item in enumerate(data):
            self.table.setItem(row, 0, QtWidgets.QTableWidgetItem(item.get('isim', '')))
            self.table.setItem(row, 1, QtWidgets.QTableWidgetItem(str(item.get('fiyat', ''))))
            self.table.setItem(row, 2, QtWidgets.QTableWidgetItem(item.get('resim', '')))
            kategori = item.get('kategori', {}).get('kategoriName', '')
            self.table.setItem(row, 3, QtWidgets.QTableWidgetItem(kategori))
            self.table.setItem(row, 4, QtWidgets.QTableWidgetItem(item.get('tarih', '')))

        self.table.resizeColumnsToContents()
        self.table.resizeRowsToContents()
        self.table.horizontalHeader().setStretchLastSection(True)


    def SearchGetData(self):
        deger=self.arama.toPlainText()
        url=f'http://127.0.0.1:8000/api/search/{deger}'
        response=requests.get(url)
        for a in response.json():
            print(a['isim'],a['fiyat'],a['resim'])


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = SecondWindow()
    window.show()
    sys.exit(app.exec_())
