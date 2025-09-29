try:
    from .main import Ui_Form
except:
    from main import Ui_Form

try:
    from ._detay.detay_contact import detay_page as detayUi
except:
    from _detay.detay_contact import detay_page as detayUi

try:
    from ._kategori_ekle.kategori_ekle_contact import MenuKategoriIletisim

except:
    from _kategori_ekle.kategori_ekle_contact import MenuKategoriIletisim


from PyQt5 import QtWidgets
import sys

class MenuKategoriHome(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.servis=MenuKategoriServis()


        self.table_load_data()
        self._tablo_widget_value()

        self.ui.pushButton.clicked.connect(self.EkleKategoriCard)
    def table_load_data(self):
        """Tüm apiden gelen veriler"""
        self.tamami=self.servis.get('')
        self.aktif_data=self.servis.get('?durum=aktif')
        self.pasif_data=self.servis.get('?durum=pasif')
        
    def _tablo_widget_value(self):
        """Burası UI dosyasında bulunan tablo widget değerlerini almamız için kullanılıyor"""
        tumu=self.ui.tableWidget
        aktif=self.ui.tableWidget_2
        pasif=self.ui.tableWidget_3
        self.tabloDoldur(self.tamami,tumu)
        self.tabloDoldur(self.aktif_data,aktif)
        self.tabloDoldur(self.pasif_data,pasif)

    def tabloDoldur(self, veriler,table):
        from PyQt5.QtWidgets import QHeaderView

        table.setRowCount(len(veriler))
        table.setColumnCount(6)  # ID, Kategori Adı, Durum, Checkbox, Düzenle, Sil
        table.setHorizontalHeaderLabels(['ID', 'Kategori Adı', 'Durum', 'Seç', 'Düzenle', 'Sil'])
        # table.setShowGrid(False)  # Çizgileri kaldırır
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
            btn_duzenle.clicked.connect(self._duzenle_clicked)
            table.setCellWidget(i, 4, btn_duzenle)

            # Sil butonu
            btn_sil = QtWidgets.QPushButton('🗑️')
            btn_sil.setProperty("id", veri['id'])
            btn_sil.clicked.connect(self._sil_clicked)
            table.setCellWidget(i, 5, btn_sil)
        header = table.horizontalHeader()#Verile tabloya tam sığsın
        header.setSectionResizeMode(QHeaderView.Stretch)#Verile tabloya tam sığsın
        

    def checkbox_degisti(self, state):
        checkbox = self.sender()
        masa_id = checkbox.property("id")
        if state == 2:
            print(f"Masa {masa_id} işaretlendi")
        else:
            print(f"Masa {masa_id} işareti kaldırıldı")

    def _duzenle_clicked(self):
        btn = self.sender()
        masa_id = btn.property("id")
        self.deger_widget = detayUi(masa_id)
        self.deger_widget.data_changed.connect(self.tablo_yukle)# Pyqt5 sinayli ile güncelleme işlemi yapılıyor
        self.deger_widget.show()

        

    def _sil_clicked(self):
        btn = self.sender()
        masa_id = btn.property("id")
        url = f'http://127.0.0.1:8000/api/kategori/delete/{masa_id}'
        response = requests.delete(url=url)
        
        if response.status_code == 204 or response.status_code == 200:
            self.tablo_yukle()
        else:
            print(f"Silme başarısız: {response.status_code}")

    def EkleKategoriCard(self):
        self.deger_widget = MenuKategoriIletisim()
        self.deger_widget.show()       

    def tablo_yukle(self):
        self.table_load_data()       
        self._tablo_widget_value()     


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
    window = MenuKategoriHome()
    window.show()
    sys.exit(app.exec_())
