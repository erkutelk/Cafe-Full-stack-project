import sys
import os
from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtGui import QPixmap
import requests

class urunGuncelleme(QtWidgets.QWidget):
    PENCERE_ISMI = 'Ürün Güncelle'
    PENCERE_BOYUT = (600, 100, 500, 650)

    def __init__(self, item, parent=None):
        super().__init__(parent)

        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        self.setStyleSheet("background-color: #f8f9fa; font-family: 'Segoe UI';")
        self.setWindowFlags(QtCore.Qt.Window | QtCore.Qt.WindowCloseButtonHint)
        self.setFixedSize(500, 650)

        self.item = item
        self.resim_path = None

        # Ana layout
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(15)

        # Başlık
        header = QtWidgets.QLabel("Ürünü Güncelle")
        header.setStyleSheet("font-size: 24px; font-weight: bold; color: #333;")
        header.setAlignment(QtCore.Qt.AlignCenter)
        main_layout.addWidget(header)

        # Ürün bilgilerini getir
        self.deger = self.urunDetay(item)

        # Ürün İsmi
        self.isim_edit = QtWidgets.QLineEdit(self.deger.get("isim", ""))
        self.isim_edit.setPlaceholderText("Ürün ismini girin")
        self.isim_edit.setFixedHeight(40)
        self.isim_edit.setStyleSheet("""
            QLineEdit {
                padding-left: 12px;
                border-radius: 10px;
                border: 1px solid #ccc;
                font-size: 14px;
                background-color: white;
            }
            QLineEdit:focus {
                border: 2px solid #38d9a9;
            }
        """)
        main_layout.addWidget(self.isim_edit)

        # Fiyat
        self.fiyat_edit = QtWidgets.QLineEdit(str(self.deger.get("fiyat", 0)))
        self.fiyat_edit.setPlaceholderText("Fiyatını girin")
        self.fiyat_edit.setFixedHeight(40)
        self.fiyat_edit.setStyleSheet(self.isim_edit.styleSheet())
        main_layout.addWidget(self.fiyat_edit)

        # Durum
        self.durum_radio = QtWidgets.QRadioButton("Aktif")
        self.durum_radio.setChecked(bool(self.deger.get("durum", False)))
        self.durum_radio.setStyleSheet("font-size: 14px;")
        main_layout.addWidget(self.durum_radio)

        # Kategori
        self.kategori_combo = QtWidgets.QComboBox()
        self.kategori_combo.setFixedHeight(40)
        self.kategori_combo.setStyleSheet("""
            QComboBox {
                border-radius: 10px;
                border: 1px solid #ccc;
                padding-left: 10px;
                font-size: 14px;
                background-color: white;
            }
            QComboBox:focus {
                border: 2px solid #38d9a9;
            }
        """)
        self.load_categories()
        # Seçili kategoriyi güvenli şekilde ayarla
        kategori_id = self.deger.get("kategori_id", None)
        if kategori_id is not None:
            index = self.kategori_combo.findData(kategori_id)
            if index >= 0:
                self.kategori_combo.setCurrentIndex(index)
        main_layout.addWidget(self.kategori_combo)

        # Resim seç
        self.resim_button = QtWidgets.QPushButton("Resim Seç")
        self.resim_button.setFixedHeight(40)
        self.resim_button.setStyleSheet("""
            QPushButton {
                background-color: #38d9a9;
                color: white;
                font-weight: bold;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #20c997;
            }
        """)
        self.resim_button.clicked.connect(self.select_image)
        main_layout.addWidget(self.resim_button)

        # Resim önizleme
        self.resim_label = QtWidgets.QLabel()
        self.resim_label.setFixedSize(250, 250)
        self.resim_label.setStyleSheet("border: 1px solid #ccc; border-radius: 10px; background-color: #fff;")
        self.resim_label.setAlignment(QtCore.Qt.AlignCenter)
        self.resim_label.setScaledContents(True)
        main_layout.addWidget(self.resim_label, alignment=QtCore.Qt.AlignCenter)

        # Resmi yükle
        self.load_image(self.deger.get("resim", ""))

        # Butonlar
        btn_layout = QtWidgets.QHBoxLayout()
        self.kaydet_btn = QtWidgets.QPushButton("Kaydet")
        self.kaydet_btn.setStyleSheet("""
            QPushButton {
                background-color: #38d9a9;
                color: white;
                font-weight: bold;
                border-radius: 12px;
                height: 40px;
            }
            QPushButton:hover { background-color: #20c997; }
        """)
        self.kaydet_btn.clicked.connect(lambda: self.kaydetButon(item))
        btn_layout.addWidget(self.kaydet_btn)

        self.sil_btn = QtWidgets.QPushButton("Sil")
        self.sil_btn.setStyleSheet("""
            QPushButton {
                background-color: #ff6b6b;
                color: white;
                font-weight: bold;
                border-radius: 12px;
                height: 40px;
            }
            QPushButton:hover { background-color: #fa5252; }
        """)
        self.sil_btn.clicked.connect(lambda: self.urun_sil(item))
        btn_layout.addWidget(self.sil_btn)

        main_layout.addLayout(btn_layout)

    def urunDetay(self, text):
        url = f'http://127.0.0.1:8000/api/menu/{text}'
        try:
            response = requests.get(url)
            return response.json()
        except:
            # Hata durumunda boş değerler dön
            return {"isim": "", "fiyat": 0, "durum": False, "kategori_id": None, "resim": ""}

    def load_categories(self):
        url = 'http://127.0.0.1:8000/api/kategori/'
        try:
            response = requests.get(url)
            kategoriler = response.json()
            for k in kategoriler:
                self.kategori_combo.addItem(k['kategoriName'], k['id'])
        except Exception as e:
            print("Kategori yüklenemedi:", e)

    def load_image(self, resim_path):
        if not resim_path:
            return
        resim_path = resim_path.lstrip("/")
        local_base = r"C:\Users\erkut\Cafe-Projects\api"
        full_path = os.path.join(local_base, resim_path)
        if os.path.exists(full_path):
            pixmap = QPixmap(full_path)
            self.resim_label.setPixmap(pixmap)
        else:
            self.resim_label.setText("Resim bulunamadı")

    def select_image(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Resim Seç", "", "Resim Dosyaları (*.png *.jpg *.jpeg)")
        if path:
            self.resim_path = path
            pixmap = QPixmap(path)
            self.resim_label.setPixmap(pixmap)

    def kaydetButon(self, ID):
        url = f'http://127.0.0.1:8000/api/update/{ID}'
        data = {
            'isim': self.isim_edit.text(),
            'fiyat': self.fiyat_edit.text(),
            'durum': str(self.durum_radio.isChecked()).lower(),
            'kategori_id': self.kategori_combo.currentData()
        }
        files = {"resim": open(self.resim_path, "rb")} if self.resim_path else None
        try:
            response = requests.put(url, data=data, files=files)
            print("Response:", response.status_code, response.text)
        except Exception as e:
            print("Güncelleme hatası:", e)

    def urun_sil(self, ID):
        try:
            url = f'http://127.0.0.1:8000/api/delete/{ID}'
            requests.delete(url)
            print(f"{url} silindi")
        except Exception as e:
            print(e)


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = urunGuncelleme(1)
    window.show()
    sys.exit(app.exec_())
