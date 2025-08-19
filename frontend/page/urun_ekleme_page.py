from PyQt5 import QtWidgets, QtGui
import requests

class urunEkleme(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Ürünler")
        self.setGeometry(500, 500, 500, 550)

        # Ürün ismi
        self.isim_edit = QtWidgets.QTextEdit(self)
        self.isim_edit.setPlaceholderText("Ürün ismini girin")
        self.isim_edit.setGeometry(50, 50, 400, 50)

        # Fiyat
        self.fiyat_edit = QtWidgets.QTextEdit(self)
        self.fiyat_edit.setPlaceholderText("Fiyatını girin")
        self.fiyat_edit.setGeometry(50, 120, 400, 50)

        # Durum
        self.durum_radio = QtWidgets.QRadioButton("Aktif", self)
        self.durum_radio.setGeometry(50, 190, 100, 30)

        # Kategori ComboBox
        self.kategori_combo = QtWidgets.QComboBox(self)
        self.kategori_combo.setGeometry(50, 230, 200, 30)
        self.load_categories()

        # Resim seç butonu
        self.resim_button = QtWidgets.QPushButton("Resim Seç", self)
        self.resim_button.setGeometry(50, 270, 100, 30)
        self.resim_button.clicked.connect(self.select_image)
        self.resim_path = None

        # Resim göstermek için QLabel
        self.resim_label = QtWidgets.QLabel(self)
        self.resim_label.setGeometry(50, 310, 200, 200)
        self.resim_label.setScaledContents(True)

        # Gönder butonu
        self.gonder_button = QtWidgets.QPushButton("Gönder", self)
        self.gonder_button.setGeometry(50, 520, 100, 30)
        self.gonder_button.clicked.connect(self.test_post)

    def load_categories(self):
        url = 'http://127.0.0.1:8000/api/kategori/'
        try:
            response = requests.get(url)
            kategoriler = response.json()
            for k in kategoriler:
                self.kategori_combo.addItem(k['kategoriName'], k['id'])
        except Exception as e:
            print("Kategori yüklenemedi:", e)

    def select_image(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Resim Seç", "", "Resim Dosyaları (*.png *.jpg *.jpeg)")
        if path:
            self.resim_path = path
            pixmap = QtGui.QPixmap(path)
            self.resim_label.setPixmap(pixmap)  # QLabel üzerinde göster
            print("Seçilen resim:", self.resim_path)

    def test_post(self):
        isim = self.isim_edit.toPlainText()
        fiyat = self.fiyat_edit.toPlainText() or '100'
        durum = self.durum_radio.isChecked()
        kategori_id = self.kategori_combo.currentData()

        if not self.resim_path:
            print("Lütfen bir resim seçin!")
            return

        url = 'http://127.0.0.1:8000/api/create/'

        data = {
            'isim': isim,
            'fiyat': fiyat,
            'kategori_id': kategori_id,
            'durum': str(durum).lower()
        }

        files = {"resim": open(self.resim_path, "rb")}

        response = requests.post(url, data=data, files=files)
    
        self.text_post_clear()


        print(response.json())



    def text_post_clear(self):
        self.isim_edit.clear()
        self.fiyat_edit.clear()
        self.durum_radio.setChecked(False)
        self.kategori_combo.setCurrentIndex(0)


if __name__=='__main__':
    app = QtWidgets.QApplication([])
    window = urunEkleme()
    window.show()
    app.exec_()
