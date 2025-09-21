from main import Ui_Form
from PyQt5 import QtWidgets
import sys

class MenuKategoriEkle(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.servis=MenuKategoriServis()
        veriler=self.servis.get()
        self.tabloDoldur(veriler)
        self.ui.pushButton.setText('Naber')

    def tabloDoldur(self, veriler):
        self.ui.tableWidget.setRowCount(len(veriler))
        self.ui.tableWidget.setColumnCount(3)         
        self.ui.tableWidget.setHorizontalHeaderLabels(['ID', 'Kategori Adı', 'Durum'])

        for i, veri in enumerate(veriler):
            self.ui.tableWidget.setItem(i, 0, QtWidgets.QTableWidgetItem(str(veri['id'])))
            self.ui.tableWidget.setItem(i, 1, QtWidgets.QTableWidgetItem(veri['kategoriName']))
            self.ui.tableWidget.setItem(i, 2, QtWidgets.QTableWidgetItem(str(veri['durum'])))

import requests
class MenuKategoriServis:
    def get(self):
        url='http://127.0.0.1:8000/api/kategori/'
        response=requests.get(url=url)
        return response.json()


#Proje çalışmıyor projenin çalışması için 
# C:\Users\erkut\Cafe-Projects\frontend\page\_menu_kategori
# Dizinine girilmesi gerekiyor
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuKategoriEkle()
    window.show()
    sys.exit(app.exec_())
