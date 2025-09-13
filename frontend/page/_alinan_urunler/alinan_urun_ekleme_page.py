import sys
import os
from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtGui import QFont, QIcon
from PyQt5.QtCore import QTimer
import requests

class AlinanUrunler(QtWidgets.QWidget):
    PENCERE_ISMI = ' '
    PENCERE_BOYUT = (600, 100, 700, 800)

    def __init__(self, item=None):
        super().__init__()
        self.item = item
        self.initUI()
        self.apply_styles()
        print(f'{self.item or "Alınan ürünler"} sayfasına geçildi'.capitalize())

    def initUI(self):
        self.setWindowTitle(f"{AlinanUrunler.PENCERE_ISMI}")
        self.setGeometry(*AlinanUrunler.PENCERE_BOYUT)
        self.setMinimumSize(600, 750)

        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(30, 20, 30, 30)
        main_layout.setSpacing(20)

        self.sayfa = QtWidgets.QLabel('Alınan Ürünler', self)
        self.sayfa.setObjectName('baslik')
        self.sayfa.setAlignment(QtCore.Qt.AlignCenter)
        main_layout.addWidget(self.sayfa)

        form_layout = QtWidgets.QFormLayout()
        form_layout.setSpacing(15)
        form_layout.setLabelAlignment(QtCore.Qt.AlignRight)
        
        self.isim = self._create_line_edit('Alınan ürünü giriniz...')
        form_layout.addRow(QtWidgets.QLabel('Ürün Adı:'), self.isim)

        miktar_layout = QtWidgets.QHBoxLayout()
        self.birim_seciniz = QtWidgets.QComboBox(self)
        self.birim_seciniz.addItem("Birimi Seçiniz")
        self.birim_seciniz.addItem("Adet", 'adet')
        self.birim_seciniz.addItem("Kilogram", 'kg')
        self.birim_seciniz.addItem("Litre", 'lt')
        self.birim_seciniz.addItem("Paket", 'paket')
        
        self.adet = self._create_line_edit('Adet...')
        self.adet.setValidator(QtGui.QDoubleValidator(0.0, 9999.99, 2))

        miktar_layout.addWidget(self.birim_seciniz)
        miktar_layout.addWidget(self.adet)
        form_layout.addRow(QtWidgets.QLabel('Birim / Adet:'), miktar_layout)

        self.birimFiyati = self._create_line_edit('Birim fiyatı giriniz örnek: 15.50')
        self.birimFiyati.setValidator(QtGui.QDoubleValidator(0.0, 999999.99, 2))
        form_layout.addRow(QtWidgets.QLabel('Birim Fiyatı (₺):'), self.birimFiyati)
        
        self.alinan_yer = QtWidgets.QComboBox(self)
        self.combobax_kategoriler(self.alinan_yer)
        form_layout.addRow(QtWidgets.QLabel('Alındığı Yer:'), self.alinan_yer)

        self.aciklama = QtWidgets.QTextEdit(self)
        self.aciklama.setPlaceholderText('Ek notlar...')
        self.aciklama.setFixedHeight(100)
        form_layout.addRow(QtWidgets.QLabel('Açıklama:'), self.aciklama)

        main_layout.addLayout(form_layout)
        main_layout.addStretch()

        self.mesaj = QtWidgets.QLabel('', self)
        self.mesaj.setAlignment(QtCore.Qt.AlignCenter)
        self.mesaj.setObjectName('mesajLabel')
        main_layout.addWidget(self.mesaj)

        self.kaydet = QtWidgets.QPushButton('Kaydet', self)
        self.kaydet.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.kaydet.setIconSize(QtCore.QSize(24, 24))
        self.kaydet.clicked.connect(self.create)
        main_layout.addWidget(self.kaydet)

    def apply_styles(self):
        self.setFont(QFont('Segoe UI', 11))
        stylesheet = """
            QWidget {
                background-color: #f0f2f5;
            }
            #baslik {
                font-size: 36px;
                font-weight: bold;
                color: #f08c00;
                margin-bottom: 20px;
            }
            QLabel {
                font-size: 14px;
                color: #34495e;
            }
            QLineEdit, QComboBox, QTextEdit {
                border: 1px solid #bdc3c7;
                border-radius: 8px;
                padding: 10px;
                font-size: 14px;
                background-color: white;
            }
            QLineEdit:focus, QComboBox:focus, QTextEdit:focus {
                border: 2px solid #f08c00;
            }
            QComboBox::drop-down {
                border: none;
            }
            QPushButton {
                background-color: #099268;
                color: white;
                font-weight: bold;
                border-radius: 8px;
                padding: 12px;
                font-size: 16px;
                border: none;
            }
            QPushButton:hover {
                background-color: #0ca678;
            }
            #mesajLabel {
                font-size: 14px;
                font-weight: bold;
            }
        """
        self.setStyleSheet(stylesheet)

    def show_message(self, text, color, duration=5000):
        self.mesaj.setText(text)
        self.mesaj.setStyleSheet(f'color: {color};')
        self.mesaj.show()
        QTimer.singleShot(duration, lambda: self.mesaj.hide())

    def create(self):
        try:
            alinan_yer_id = self.alinan_yer.currentData()
            if not alinan_yer_id:
                self.show_message('Lütfen bir satıcı seçin.', 'red')
                return

            data = {
                "isim": self.isim.text(),
                "miktar": self.adet.text(),
                "birim": self.birim_secme(),
                "birim_fiyat": self.birimFiyati.text(),
                "alinan_yer_id": int(alinan_yer_id),
                "aciklama": self.aciklama.toPlainText()
            }
            
            servis = AlinanUrunServis()
            response = servis.alinan_urun_olustur(data)
            
            if response.status_code == 201:
                self.show_message('Başarıyla eklendi', 'green')
                self.isim.clear()
                self.adet.clear()
                self.birimFiyati.clear()
                self.aciklama.clear()
                self.birim_seciniz.setCurrentIndex(0)
                self.alinan_yer.setCurrentIndex(0)
            else:
                self.show_message(f'Hata: {response.json()}', 'red')

        except Exception as e:
            self.show_message(f'Bir hata oluştu: {e}', 'red')

    def combobax_kategoriler(self, combobox):
        try:
            servis = AlinanUrunServis()
            kategoriler = servis.alinan_yer_liste()
            combobox.addItem("Satıcı Seçiniz...", None)
            for k in kategoriler:
                combobox.addItem(k['Satici_ismi'], k['id'])
        except Exception as e:
            print("Kategori yüklenemedi:", e)
            self.show_message("Satıcılar yüklenemedi.", "red")

    def birim_secme(self):
        return self.birim_seciniz.currentData()

    def _create_line_edit(self, text):
        isim = QtWidgets.QLineEdit(self)
        isim.setPlaceholderText(text)
        return isim

class AlinanUrunServis:
    BASE_URL = 'http://127.0.0.1:8000/api/alinan-urun/'
    ALINAN_YER_LISTE_URL = f'{BASE_URL}list'
    ALINAN_URUN_OLUSUTRMA_URL = f'{BASE_URL}urunler/create'

    def alinan_urun_olustur(self, data):
        try:
            response = requests.post(url=self.ALINAN_URUN_OLUSUTRMA_URL, data=data)
            return response
        except Exception as e:
            print('Eklenirken bir hata oluştu', e)
    
    def alinan_yer_liste(self):
        response = requests.get(url=self.ALINAN_YER_LISTE_URL)
        kategoriler = response.json()
        return kategoriler

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = AlinanUrunler()
    window.show()
    sys.exit(app.exec_())