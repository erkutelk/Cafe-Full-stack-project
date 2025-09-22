try:
    from .main import Ui_Form
except:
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
        self.create_label(veriler)
        self.ui.pushButton.setText('Ara')

    def tabloDoldur(self, veriler):
        self.ui.tableWidget.setRowCount(len(veriler))
        self.ui.tableWidget.setColumnCount(3)         
        self.ui.tableWidget.setHorizontalHeaderLabels(['ID', 'Kategori Adı', 'Durum'])
        self.ui.tableWidget.setShowGrid(False)#Çizgileri kaldırır

        for i, veri in enumerate(veriler):
            self.ui.tableWidget.setItem(i, 0, QtWidgets.QTableWidgetItem(str(veri['id'])))
            self.ui.tableWidget.setItem(i, 1, QtWidgets.QTableWidgetItem(veri['kategoriName']))

            

            self.ui.tableWidget.setItem(i, 2, QtWidgets.QTableWidgetItem(str(veri['durum'])))

    def create_label(self, value):
        # Mevcut layout'u kaldırıyoruz veya kullanmayacağız, yeni bir scroll area oluşturuyoruz
        scroll = QtWidgets.QScrollArea(self.ui.gridLayoutWidget)
        scroll.setWidgetResizable(True)  # İçerik büyüdükçe scroll'u otomatik ayarla
        scroll.setStyleSheet('border:0px; background-color:white;')

        container = QtWidgets.QWidget()  # Scroll alanının içindeki widget
        vbox = QtWidgets.QVBoxLayout(container)  # Dikey layout kullanıyoruz

        for a in value:
            hbox = QtWidgets.QHBoxLayout()  # Her satır için yatay layout
            self.kutu = QtWidgets.QCheckBox()
            kategori_label = QtWidgets.QLabel(a['kategoriName'])
            durum_label = QtWidgets.QLabel(str(a['durum']))
            push = QtWidgets.QPushButton('🖋️')
            push2 = QtWidgets.QPushButton('🗑️')
            self.kutu = QtWidgets.QCheckBox(self)
            self.kutu.setProperty("id", a['id'])
            self.kutu.stateChanged.connect(self.checkbox_degisti)

            hbox.addWidget(self.kutu)
            hbox.addWidget(kategori_label)
            hbox.addWidget(durum_label)
            hbox.addWidget(push)
            hbox.addWidget(push2)

            vbox.addLayout(hbox)  # Her satırı dikey layout'a ekle

        scroll.setWidget(container)  # Container'ı scroll alanına ekle
        self.ui.gridLayout.addWidget(scroll)  # Grid layout içine scroll alanını ekle

            

    def checkbox_degisti(self, state):
        checkbox = self.sender()
        masa_id = checkbox.property("id")
        if state == 2:
            print(f"Masa {masa_id} işaretlendi")
        else:
            print(f"Masa {masa_id} işareti kaldırıldı")


            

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
