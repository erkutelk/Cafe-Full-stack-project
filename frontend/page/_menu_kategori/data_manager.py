try:
    from .main import Ui_Form
except:
    from main import Ui_Form

try:
    from ._detay.detay_contact import detay_page as detayUi
except:
    from _detay.detay_contact import detay_page as detayUi
from PyQt5 import QtWidgets
import sys

class MenuKategoriEkle(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.servis=MenuKategoriServis()
        aktif_data=self.servis.get('?durum=aktif')
        veriler2=self.servis.get('')
        pasif_data=self.servis.get('?durum=pasif')
        aktif=self.ui.tableWidget
        pasif=self.ui.tableWidget_2
        tumu=self.ui.tableWidget_3




        self.tabloDoldur(aktif_data,aktif)
        self.tabloDoldur(veriler2,pasif)
        self.tabloDoldur(pasif_data,tumu)
        # self.create_label(veriler)
        self.ui.pushButton.setText('Ara')
        


    def tabloDoldur(self, veriler,table):
        table.setRowCount(len(veriler))
        table.setColumnCount(6)  # ID, Kategori Adı, Durum, Checkbox, Düzenle, Sil
        table.setHorizontalHeaderLabels(['ID', 'Kategori Adı', 'Durum', 'Seç', 'Düzenle', 'Sil'])
        table.setShowGrid(False)  # Çizgileri kaldırır
        for i, veri in enumerate(veriler):
            # Normal hücreler
            # Checkbox ekle
            checkbox = QtWidgets.QCheckBox()
            checkbox.setProperty("id", veri['id'])
            checkbox.stateChanged.connect(self.checkbox_degisti)
            table.setCellWidget(i, 0, checkbox)


            table.setItem(i, 1, QtWidgets.QTableWidgetItem(str(veri['id'])))
            table.setItem(i, 2, QtWidgets.QTableWidgetItem(veri['kategoriName']))
            table.setItem(i, 3, QtWidgets.QTableWidgetItem(str(veri['durum'])))



            # Düzenle butonu
            btn_duzenle = QtWidgets.QPushButton('🖋️')
            btn_duzenle.setProperty("id", veri['id'])
            btn_duzenle.clicked.connect(self.duzenle_clicked)
            table.setCellWidget(i, 4, btn_duzenle)

            # Sil butonu
            btn_sil = QtWidgets.QPushButton('🗑️')
            btn_sil.setProperty("id", veri['id'])
            btn_sil.clicked.connect(self.sil_clicked)
            table.setCellWidget(i, 5, btn_sil)
        

    def checkbox_degisti(self, state):
        checkbox = self.sender()
        masa_id = checkbox.property("id")
        if state == 2:
            print(f"Masa {masa_id} işaretlendi")
        else:
            print(f"Masa {masa_id} işareti kaldırıldı")


    def duzenle_clicked(self):
        btn = self.sender()
        masa_id = btn.property("id")
        print(masa_id,'......')
        print(f"Düzenle butonuna tıklandı: {masa_id}")

        # Burada detay sınıfına id parametresini gönderiyoruz
        self.deger_widget = detayUi(masa_id)
        self.deger_widget.show()
        

    def sil_clicked(self):
        btn = self.sender()
        masa_id = btn.property("id")
        print(f"Sil butonuna tıklandı: {masa_id}")

    # def create_label(self, value):
    #     # Mevcut layout'u kaldırıyoruz veya kullanmayacağız, yeni bir scroll area oluşturuyoruz
    #     scroll = QtWidgets.QScrollArea(self.ui.gridLayoutWidget)
    #     scroll.setWidgetResizable(True)  # İçerik büyüdükçe scroll'u otomatik ayarla
    #     scroll.setStyleSheet('border:0px; background-color:white;')

    #     container = QtWidgets.QWidget()  # Scroll alanının içindeki widget
    #     vbox = QtWidgets.QVBoxLayout(container)  # Dikey layout kullanıyoruz

    #     for a in value:
    #         hbox = QtWidgets.QHBoxLayout()  # Her satır için yatay layout
    #         self.kutu = QtWidgets.QCheckBox()
    #         kategori_label = QtWidgets.QLabel(a['kategoriName'])
    #         durum_label = QtWidgets.QLabel(str(a['durum']))
    #         push = QtWidgets.QPushButton('🖋️')
    #         push2 = QtWidgets.QPushButton('🗑️')
    #         self.kutu = QtWidgets.QCheckBox(self)
    #         self.kutu.setProperty("id", a['id'])
    #         self.kutu.stateChanged.connect(self.checkbox_degisti)

    #         hbox.addWidget(self.kutu)
    #         hbox.addWidget(kategori_label)
    #         hbox.addWidget(durum_label)
    #         hbox.addWidget(push)
    #         hbox.addWidget(push2)

    #         vbox.addLayout(hbox)  # Her satırı dikey layout'a ekle

    #     scroll.setWidget(container)  # Container'ı scroll alanına ekle
    #     self.ui.gridLayout.addWidget(scroll)  # Grid layout içine scroll alanını ekle

            

    def checkbox_degisti(self, state):
        checkbox = self.sender()
        masa_id = checkbox.property("id")
        if state == 2:
            print(f"Masa {masa_id} işaretlendi")
        else:
            print(f"Masa {masa_id} işareti kaldırıldı")


            

import requests
class MenuKategoriServis:
    def get(self,text):
        url=f'http://127.0.0.1:8000/api/kategori/{text}'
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
