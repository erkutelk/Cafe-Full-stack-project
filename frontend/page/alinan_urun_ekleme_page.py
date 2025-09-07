import sys
import os
from PyQt5 import QtWidgets, QtCore,QtGui
from PyQt5.QtGui import QPixmap
import requests

class AlinanUrunler(QtWidgets.QWidget):
    PENCERE_ISMI=' '
    PENCERE_BOYUT=(600,100,800,600)

    def __init__(self, item=None):
        super().__init__()
        self.item = item
        print(f'{self.item} sayfasına geçildi'.capitalize())

        self.setWindowTitle(f"{AlinanUrunler.PENCERE_ISMI}")
        self.setGeometry(*AlinanUrunler.PENCERE_BOYUT)

        self.sayfa=QtWidgets.QLabel('Alınan Ürünler',self)
        self.sayfa.setStyleSheet('color:#f08c00;')
        self.sayfa.setGeometry(20,50,800,200)
        baslik = self.sayfa.font()
        baslik.setPointSize(40)
        self.sayfa.setFont(baslik)    

        # LineEdit bilgileri
        self.isim=self._create_line_edit((20,250,600,50),'Alınan ürünü giriniz...')
        self.adet=self._create_line_edit((325,320,290,50),'Adet...')
        self.birimFiyati=self._create_line_edit((20,400,600,50),'Birim fiyatı giriniz örnek: 15.50')
        self.aciklama=self._create_line_edit((20,480,600,150),'Ek notlar...')

        self.birim_seciniz=QtWidgets.QComboBox(self)
        self.birim_seciniz.setGeometry(20,320,290,50)
        self.birim_seciniz.addItem("Birimi Seçiniz")
        self.birim_seciniz.addItem("Adet",'adet')
        self.birim_seciniz.addItem("Kilogram",'kg')
        self.birim_seciniz.addItem("Litre",'lt')
        self.birim_seciniz.addItem("Paket",'paket')
        self.birim_seciniz.setCurrentIndex(0)
        font = self.birim_seciniz.font()
        font.setPointSize(12)
        self.birim_seciniz.setStyleSheet('border-radius:10px;')
        self.birim_seciniz.setFont(font)


        self.alinan_yer=QtWidgets.QComboBox(self)
        self.alinan_yer.setGeometry(20,650,600,50)
        self.alinan_yer.setStyleSheet('border-radius:10px;')
        self.alinan_yer.setFont(font)
        self.alinan_yer.setStyleSheet('border-radius:10px;')
        self.combobax_kategoriler(combobox=self.alinan_yer)
        


        self.kaydet=QtWidgets.QPushButton('Kaydet',self)
        self.kaydet.setGeometry(20,750,200,50)
        self.kaydet.setStyleSheet('background-color:#099268; border-radius:10px; color:white;')
        self.kaydet.clicked.connect(self.create)

        self.mesaj = QtWidgets.QLabel('', self)
        self.mesaj.setGeometry(250, 750, 5000, 50)
        self.mesaj.setStyleSheet('font-weight: bold;')
        self.mesaj.hide()


    def create(self):
        alinan_yer_id = int(self.alinan_yer.currentData())
        print("alinan ürün id",alinan_yer_id)
        data = {
            "isim": self.isim.text(),
            "miktar": self.adet.text(),
            "birim": self.birim_secme(),
            "birim_fiyat": self.birimFiyati.text(),
            "alinan_yer_id": alinan_yer_id,
            "aciklama": self.aciklama.text()
        }
        try:
            servis=AlinanUrunServis()
            response=servis.alinan_urun_olustur(data)
            if response.status_code == 201:
                self.mesaj.setText('Başarıyla eklendi')
                self.mesaj.setStyleSheet('color: green; font-weight: bold;')
            else:
                self.mesaj.setText(f'Eklenirken bir hata meydana geldi {response.json()}')
                self.mesaj.setStyleSheet('color: red; font-weight: bold;')
        except Exception as e:
            self.mesaj.setText(f'Hata oluştu: {e}')
            self.mesaj.setStyleSheet('color: red; font-weight: bold;')

        self.mesaj.show()


    def combobax_kategoriler(self,combobox):
        try:
            servis=AlinanUrunServis()
            kategoriler=servis.alinan_yer_liste()
            print(kategoriler)
            for k in kategoriler:
                combobox.addItem(k['Satici_ismi'], k['id'])
        except Exception as e:
            print("Kategori yüklenemedi:", e)

    def birim_secme(self):
        secili_deger = self.birim_seciniz.currentData()
        return secili_deger
    
    
    def _create_line_edit(self,konum,text):
        isim=QtWidgets.QLineEdit(self)
        isim.setPlaceholderText(text)
        isim.setGeometry(*konum)
        isim.setStyleSheet('border-radius:10px;')
        font = isim.font()
        font.setPointSize(12)
        isim.setFont(font)
        return isim
    
    

class AlinanUrunServis:
    BASE_URL='http://127.0.0.1:8000/api/alinan-urun/'
    ALINAN_YER_LISTE_URL=f'{BASE_URL}list'
    ALINAN_URUN_OLUSUTRMA_URL=f'{BASE_URL}urunler/create'

    def alinan_urun_olustur(self,data):
        try:
            response = requests.post(url=self.ALINAN_URUN_OLUSUTRMA_URL,data=data)
            return response
        except Exception as e:
            print('Eklenirken bir hata oluştu',e)
    
    def alinan_yer_liste(self):
        response = requests.get(url=self.ALINAN_YER_LISTE_URL)
        kategoriler = response.json()
        return kategoriler


    

    
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = AlinanUrunler()
    window.show()
    sys.exit(app.exec_())
