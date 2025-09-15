import sys
from PyQt5 import QtWidgets, QtCore
import requests


class Stok_Guncelle(QtWidgets.QWidget):
    PENCERE_ISMI = 'Ürün Güncelle'
    PENCERE_BOYUT = (600, 100, 500, 650)

    def __init__(self, item=1, parent=None):
        super().__init__(parent)

        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        self.setStyleSheet("""
            QWidget {
                background-color: #f8f9fa;
                font-family: 'Segoe UI';
                font-size: 14px;
            }
            QGroupBox {
                font-weight: bold;
                border: 1px solid #ccc;
                border-radius: 10px;
                margin-top: 10px;
                padding: 10px;
            }
            QPushButton {
                background-color: #007bff;
                color: white;
                padding: 8px 16px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QLineEdit, QTextEdit {
                background-color: white;
                border: 1px solid #ccc;
                border-radius: 6px;
                padding: 5px;
            }
        """)
        self.setWindowFlags(QtCore.Qt.Window | QtCore.Qt.WindowCloseButtonHint)
        self.setFixedSize(500, 650)

        self.item = item
        self.resim_path = None
        self.initUI()
        self.UrunGet(item)

    def initUI(self):
        main_layout = QtWidgets.QVBoxLayout(self)

        stok_group = QtWidgets.QGroupBox("Stok Güncelleme")
        stok_layout = QtWidgets.QFormLayout()

        self.stok_input = QtWidgets.QLineEdit()
        self.uyari_stok_input = QtWidgets.QLineEdit()



        stok_layout.addRow("Stok:", self.stok_input)
        stok_layout.addRow("Uyarı Stok:", self.uyari_stok_input)

        stok_group.setLayout(stok_layout)
        main_layout.addWidget(stok_group)

        self.info_group = QtWidgets.QGroupBox("Ürün Bilgileri")
        self.info_layout = QtWidgets.QFormLayout()

        self.label_isim = QtWidgets.QLabel("-")
        self.label_fiyat = QtWidgets.QLabel("-")
        self.label_tarih = QtWidgets.QLabel("-")
        self.label_id = QtWidgets.QLabel("-")
        self.label_kategori = QtWidgets.QLabel("-")
        self.label_son_guncelleme = QtWidgets.QLabel("-")
        self.label_stok = QtWidgets.QLabel("-")
        self.label_uyari_stok = QtWidgets.QLabel("-") 

        self.info_layout.addRow("İsim:", self.label_isim)
        self.info_layout.addRow("Fiyat:", self.label_fiyat)
        self.info_layout.addRow("Tarih:", self.label_tarih)
        self.info_layout.addRow("ID:", self.label_id)
        self.info_layout.addRow("Kategori:", self.label_kategori)
        self.info_layout.addRow("Son Güncelleme:", self.label_son_guncelleme)
        self.info_layout.addRow("Stok:", self.label_stok)
        self.info_layout.addRow("Uyarı Stok:", self.label_uyari_stok) 

        self.info_group.setLayout(self.info_layout)
        main_layout.addWidget(self.info_group)

        btn_layout = QtWidgets.QHBoxLayout()
        self.btn_guncelle = QtWidgets.QPushButton("Güncelle")
        self.btn_guncelle.clicked.connect(self.guncelle_button_click_funcation)
        self.btn_kapat = QtWidgets.QPushButton("Kapat")
        self.btn_kapat.clicked.connect(self.close)

        btn_layout.addWidget(self.btn_guncelle)
        btn_layout.addWidget(self.btn_kapat)
        main_layout.addLayout(btn_layout)

    def UrunGet(self, item):
        service = StokTakipGuncelleService()
        stok_ = service.stok_get(item)

        deger = stok_['Menu_Urun_ID']
        kategori = deger['kategori']

        self.label_isim.setText(str(deger['isim']))
        self.label_fiyat.setText(str(deger['fiyat']))
        self.label_tarih.setText(str(deger['tarih']))
        self.label_id.setText(str(deger['id']))
        self.label_kategori.setText(str(kategori['kategoriName']))
        self.label_son_guncelleme.setText(str(stok_['Son_Guncelleme']))
        self.label_stok.setText(str(stok_['Stok']))
        self.label_uyari_stok.setText(str(stok_['Uyari_Stok']))

    def guncelle_button_click_funcation(self):
        from PyQt5.QtWidgets import QMessageBox


        stok = self.stok_input.text()# Inputların textlerini almak için yazdık
        uyari_stok = self.uyari_stok_input.text() # Inputların textlerini almak
        service = StokTakipGuncelleService()
        if uyari_stok>stok:
            QMessageBox.warning(self, "Hata", "Lütfen stok ve uyarı stok değerlerini giriniz.")
        else:
            QMessageBox.information(self, "Başarılı", "Başarılı bir şekilde güncellendi")

            value = service.stok_guncelle(self.item, stok, uyari_stok)


class StokTakipGuncelleService:
    BASE_URL = 'http://127.0.0.1:8000'

    def stok_get(self, id):
        url = f'{self.BASE_URL}/stok-get/{id}'
        response = requests.get(url)
        return response.json()

    def stok_guncelle(self, id, stok, uyari_stok):
        url = f'{self.BASE_URL}/stok-guncelle/{id}'
        data = {
            "Stok": stok,
            "Uyari_Stok": uyari_stok
        }
        response = requests.put(url=url, json=data)
        return response.json()


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Stok_Guncelle()
    window.show()
    sys.exit(app.exec_())
