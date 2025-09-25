import sys
from PyQt5 import QtWidgets, QtGui, QtCore
try:
    from alinan_urun_ekle_ds import Ui_Form
except:
    from .alinan_urun_ekle_ds import Ui_Form
import requests

class AlinanUrunEkle(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # Türkçesi
        # self.ui.comboBox.addItem("Select Unit", None)
        # self.ui.comboBox.addItem("Adet", 'adet')
        # self.ui.comboBox.addItem("Kilogram", 'kg')
        # self.ui.comboBox.addItem("Litre", 'lt')
        # self.ui.comboBox.addItem("Paket", 'paket')

        #İngilizcesi
        self.ui.comboBox.addItem("Select Unit", None)
        self.ui.comboBox.addItem("Piece", 'adet')
        self.ui.comboBox.addItem("Kilogram", 'kg')
        self.ui.comboBox.addItem("Liter", 'lt')
        self.ui.comboBox.addItem("Package", 'paket')

        self.populate_saticilar()

        # Buton bağlantıları
        self.ui.pushButton.clicked.connect(self.kaydet)
        self.ui.pushButton_2.clicked.connect(self.close)

    def populate_saticilar(self):
        try:
            servis = AlinanUrunServis()
            kategoriler = servis.alinan_yer_liste()
            self.ui.comboBox_2.addItem("Select Seller", None)
            for k in kategoriler:
                self.ui.comboBox_2.addItem(k['Satici_ismi'], k['id'])
        except Exception as e:
            print("Satıcılar yüklenemedi:", e)
            QtWidgets.QMessageBox.warning(self, "Error", "Satıcılar yüklenemedi.")

    def kaydet(self):
        isim = self.ui.lineEdit.text()
        birim = self.ui.comboBox.currentData()
        birim_fiyat = self.ui.lineEdit_2.text()
        alinan_yer_id = self.ui.comboBox_2.currentData()
        aciklama = self.ui.textEdit.toPlainText()


        data = {
            "isim": isim,
            "birim": birim,
            "birim_fiyat": birim_fiyat,
            "alinan_yer_id": int(alinan_yer_id),
            "aciklama": aciklama
        }

        servis = AlinanUrunServis()
        response = servis.alinan_urun_olustur(data)
        if response and response.status_code == 201:
            QtWidgets.QMessageBox.information(self, "Başarılı", "Ürün başarıyla eklendi.")
            self.clear_fields()
        else:
            QtWidgets.QMessageBox.critical(self, "Hata", f"Ekleme sırasında hata oluştu: {response.text if response else 'No Response'}")

    def clear_fields(self):
        self.ui.lineEdit.clear()
        self.ui.lineEdit_3.clear()
        self.ui.lineEdit_2.clear()
        self.ui.textEdit.clear()
        self.ui.comboBox.setCurrentIndex(0)
        self.ui.comboBox_2.setCurrentIndex(0)


class AlinanUrunServis:
    BASE_URL = 'http://127.0.0.1:8000/api/alinan-urun/'
    ALINAN_YER_LISTE_URL = f'{BASE_URL}list'
    ALINAN_URUN_OLUSTURMA_URL = f'{BASE_URL}urunler/create'

    def alinan_urun_olustur(self, data):
        try:
            response = requests.post(url=self.ALINAN_URUN_OLUSTURMA_URL, data=data)
            return response
        except Exception as e:
            print('Eklenirken hata oluştu:', e)

    def alinan_yer_liste(self):
        response = requests.get(url=self.ALINAN_YER_LISTE_URL)
        return response.json()


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = AlinanUrunEkle()
    window.show()
    sys.exit(app.exec_())
