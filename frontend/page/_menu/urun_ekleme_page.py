from PyQt5 import QtWidgets, QtGui, QtCore
import requests

class urunEkleme(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Ürün Ekle")
        self.setGeometry(500, 100, 400, 550)
        self.setFixedSize(400, 550)

        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # Başlık
        header = QtWidgets.QLabel("Add New Product")
        header.setAlignment(QtCore.Qt.AlignCenter)
        header.setStyleSheet("font-size: 24px; font-weight: bold;")
        main_layout.addWidget(header)

        # Ürün ismi
        self.isim_edit = QtWidgets.QLineEdit()
        self.isim_edit.setPlaceholderText("Product name")
        main_layout.addWidget(self.isim_edit)

        # Fiyat
        self.fiyat_edit = QtWidgets.QLineEdit()
        self.fiyat_edit.setPlaceholderText("Price")
        main_layout.addWidget(self.fiyat_edit)

        # Durum
        self.durum_radio = QtWidgets.QRadioButton("Active")
        main_layout.addWidget(self.durum_radio)

        # Kategori
        self.kategori_combo = QtWidgets.QComboBox()
        main_layout.addWidget(self.kategori_combo)
        self.load_categories()

        # Resim seç
        self.resim_button = QtWidgets.QPushButton("Select image")
        self.resim_button.clicked.connect(self.select_image)
        main_layout.addWidget(self.resim_button)

        # Resim önizleme
        self.resim_label = QtWidgets.QLabel()
        self.resim_label.setFixedSize(200, 200)
        self.resim_label.setAlignment(QtCore.Qt.AlignCenter)
        self.resim_label.setStyleSheet("border: 1px solid #aaa;")
        self.resim_label.setScaledContents(True)
        main_layout.addWidget(self.resim_label, alignment=QtCore.Qt.AlignCenter)

        # Gönder butonu
        self.gonder_button = QtWidgets.QPushButton("Send")
        self.gonder_button.clicked.connect(self.test_post)
        main_layout.addWidget(self.gonder_button)

    def load_categories(self):
        try:
            servis = MenuUrunEklemeServis()
            kategoriler = servis.Kategoriler()
            for k in kategoriler:
                self.kategori_combo.addItem(k['kategoriName'], k['id'])
        except Exception as e:
            print("Kategori yüklenemedi:", e)

    def select_image(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Resim Seç", "", "Resim Dosyaları (*.png *.jpg *.jpeg)")
        if path:
            self.resim_path = path
            self.resim_label.setPixmap(QtGui.QPixmap(path))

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
                resim_path=getattr(self, "resim_path", None)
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
            return response.json()
        except Exception as e:
            print("Kategori yüklenemedi:", e)

    def create(self, isim, fiyat, kategori_id, durum, resim_path: str = None):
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

            response = requests.post(self.CREATE_API, data=data, files=files if files else None)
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
