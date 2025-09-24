from PyQt5 import QtWidgets, QtGui, QtCore
import requests

class urunEkleme(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Menü Ekle")
        self.setGeometry(500, 100, 500, 650)
        self.setStyleSheet("background-color: #f8f9fa; font-family: 'Segoe UI';")

        self.setWindowFlags(QtCore.Qt.Window | QtCore.Qt.WindowCloseButtonHint)
        self.setFixedSize(500, 650)  # Pencereyi sabit boyutta yapar

        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

        # Başlık
        header = QtWidgets.QLabel("Yeni Ürün Ekle")
        header.setStyleSheet("font-size: 28px; font-weight: bold; color: #333;")
        header.setAlignment(QtCore.Qt.AlignCenter)
        main_layout.addWidget(header)

        # Ürün ismi
        self.isim_edit = QtWidgets.QLineEdit()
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
        self.fiyat_edit = QtWidgets.QLineEdit()
        self.fiyat_edit.setPlaceholderText("Fiyatını girin")
        self.fiyat_edit.setFixedHeight(40)
        self.fiyat_edit.setStyleSheet("""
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
        main_layout.addWidget(self.fiyat_edit)

        # Durum
        durum_layout = QtWidgets.QHBoxLayout()
        self.durum_radio = QtWidgets.QRadioButton("Aktif")
        self.durum_radio.setStyleSheet("font-size: 14px;")
        durum_layout.addWidget(self.durum_radio)
        durum_layout.addStretch()
        main_layout.addLayout(durum_layout)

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

        # Gönder butonu
        self.gonder_button = QtWidgets.QPushButton("Gönder")
        self.gonder_button.setFixedHeight(45)
        self.gonder_button.setStyleSheet("""
            QPushButton {
                background-color: #38d9a9;
                color: white;
                font-weight: bold;
                font-size: 16px;
                border-radius: 12px;
            }
            QPushButton:hover {
                background-color: #20c997;
            }
            QPushButton:pressed {
                background-color: #12b886;
            }
        """)
        self.gonder_button.clicked.connect(self.test_post)
        main_layout.addWidget(self.gonder_button)

    def load_categories(self):
        try:
            servis=MenuUrunEklemeServis()
            kategoriler=servis.Kategoriler()
            for k in kategoriler:
                self.kategori_combo.addItem(k['kategoriName'], k['id'])
        except Exception as e:
            print("Kategori yüklenemedi:", e)

    def select_image(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Resim Seç", "", "Resim Dosyaları (*.png *.jpg *.jpeg)")
        if path:
            self.resim_path = path
            pixmap = QtGui.QPixmap(path)
            self.resim_label.setPixmap(pixmap)
            print("Seçilen resim:", self.resim_path)

    def test_post(self):
        try:
            isim = self.isim_edit.text()
            fiyat = self.fiyat_edit.text() or '100'
            durum = self.durum_radio.isChecked()
            kategori_id = self.kategori_combo.currentData()

            servis = MenuUrunEklemeServis()
            servis.create(
                isim=isim,
                fiyat=fiyat,
                durum=durum,
                kategori_id=kategori_id,
                resim_path=getattr(self, "resim_path", None)  # Burada path'i gönderiyoruz
            )

            self.clear_form()
        except Exception as e:
            QtWidgets.QMessageBox.warning(self, "Hata", f"Veri gönderilemedi: {e}")



    def clear_form(self):
        self.isim_edit.clear()
        self.fiyat_edit.clear()
        self.durum_radio.setChecked(False)
        self.kategori_combo.setCurrentIndex(0)
        self.resim_label.clear()
        self.resim_path = None


class MenuUrunEklemeServis:
    KATEGORILER_API='http://127.0.0.1:8000/api/kategori/'
    CREATE_API='http://127.0.0.1:8000/api/create/'

    def Kategoriler(self):
        try:
            response = requests.get(self.KATEGORILER_API)
            kategoriler = response.json()

            return kategoriler
        except Exception as e:
            print("Kategori yüklenemedi:", e)

    def create(self, isim, fiyat, kategori_id, durum, resim_path: str = None):#Resim için path alıyoruz
        data = {
            'isim': isim,
            'fiyat': fiyat,
            'kategori_id': kategori_id,
            'durum': str(durum).lower()
        }

        files = {}
        try:
            if resim_path:
                files["resim"] = open(resim_path, "rb")

            if files:
                response = requests.post(self.CREATE_API, data=data, files=files)
            else:
                response = requests.post(self.CREATE_API, data=data)

            print("API Yanıtı:", response.status_code, response.text)
        except Exception as e:
            print("Hata meydana geldi:", e)
        finally:
            if files:
                files["resim"].close()




if __name__ == '__main__':
    app = QtWidgets.QApplication([])
    window = urunEkleme()
    window.show()
    app.exec_()
