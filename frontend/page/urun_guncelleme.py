import sys
import os
from PyQt5 import QtWidgets, QtCore,QtGui
from PyQt5.QtGui import QPixmap
import requests

class urunGuncelleme(QtWidgets.QWidget):
    PENCERE_ISMI=' '
    PENCERE_BOYUT=(600,100,800,600)

    def __init__(self, item, parent=None):
        super().__init__(parent)
        print('Sayfaya geçti', item)

        self.setWindowTitle(f"{urunGuncelleme.PENCERE_ISMI}")
        self.setGeometry(*urunGuncelleme.PENCERE_BOYUT)
        self.get_urunler(item)
        self.kaydetButton=QtWidgets.QPushButton('Kaydet',self)
        self.kaydetButton.setGeometry(50, 520, 100, 30)

        self.kaydetButton.clicked.connect(lambda:self.kaydetButon(item))

        # Ürün silmek için kullanılan kısımlar
        self.sil_btn=QtWidgets.QPushButton('Sil',self)
        self.sil_btn.move(100,200)
        self.sil_btn.clicked.connect(lambda:self.urun_sil(item))


    def get_urunler(self, text):
        deger = self.urunDetay(text)

        # Ürün İsmi
        self.isim_label = QtWidgets.QLabel('Ürün İsmi', self)
        self.isim_label.move(50, 135)
        self.isim = QtWidgets.QTextEdit(f'{deger["isim"]}', self)
        self.isim.move(50, 150)
        self.isim.resize(120, 35)
        
        # Tarih
        self.tarih_label = QtWidgets.QLabel('Eklenme Tarihi', self)
        self.tarih_label.move(50, 460)
        self.tarih = QtWidgets.QTextEdit(f'{deger["tarih"]}', self)
        self.tarih.move(50, 480)
        self.tarih.resize(120, 35)

        #  Fiyat
        self.fiyat_label = QtWidgets.QLabel('Fiyat', self)
        self.fiyat_label.move(50, 205)
        self.fiyat = QtWidgets.QTextEdit(str(deger["fiyat"]), self)
        self.fiyat.move(50, 220)
        self.fiyat.resize(120, 35)

        #  Kategori 
        self.label_kategori = QtWidgets.QLabel('Kategori', self)
        self.label_kategori.move(50, 265)
        self.kategori_combo = QtWidgets.QComboBox(self)
        self.kategori_combo.setGeometry(50, 230, 200, 30)
        self.kategori_combo.move(50,290)
        self.load_categories()

        # ID
        self.id_label = QtWidgets.QLabel('ID', self)
        self.id_label.move(50, 380)
        self.id = QtWidgets.QTextEdit(f'{deger["id"]}', self)
        self.id.move(50, 400)
        self.id.resize(120, 35)

        # Kategori seçme işlemi
        self.durum_radio = QtWidgets.QRadioButton("Durum", self)
        self.durum_radio.setGeometry(50, 260, 150, 150)
        self.durum_radio.setChecked(bool(deger['durum']))

        # Resim
        self.resim_label = QtWidgets.QLabel(self)
        self.resim_label.move(200, 150)

        # Resim seçmek için
        self.resim_button = QtWidgets.QPushButton("Resim Seç", self)
        self.resim_button.setGeometry(280, 270, 100, 30)
        self.resim_button.clicked.connect(self.select_image)
        self.resim_path = None
        resim_path = deger["resim"].lstrip("/")  # Baştaki / değeri silmek için kullanılır
        local_base = r"C:\Users\erkut\Cafe-Projects\api"  # api klasörü
        full_path = os.path.join(local_base, resim_path)

        if os.path.exists(full_path):
            pixmap = QPixmap(full_path)
            self.resim_label.setPixmap(pixmap.scaled(300, 300, QtCore.Qt.KeepAspectRatio))
        else:
            print("Resim bulunamadı:", full_path)
            self.resim_label.setText("Resim bulunamadı")
            self.resim_label.resize(500, 500)

    def urunDetay(self, text):
        url = f'http://127.0.0.1:8000/api/menu/{text}'
        import requests
        response = requests.get(url)
        deger = response.json()
        return deger
    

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
        """Resim seçme dosyaları açma işlemini burası yapıyor"""
        path, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Resim Seç", "", "Resim Dosyaları (*.png *.jpg *.jpeg)")
        if path:
            self.resim_path = path
            pixmap = QtGui.QPixmap(path)
            self.resim_label.setPixmap(pixmap)

    def kaydetButon(self, ID):
        url = f'http://127.0.0.1:8000/api/update/{ID}'

        data = {
            'isim': self.isim.toPlainText(),
            'fiyat': self.fiyat.toPlainText(),
            'durum': str(self.durum_radio.isChecked()).lower(),
            'kategori_id': self.kategori_combo.currentData()
        }
        print(data)

        files = None
        if self.resim_path:#Eğer dosya varsa 
            files = {"resim": open(self.resim_path, "rb")}

        print("PUT datası:", data)
        try:
            response = requests.put(url=url, data=data, files=files)
            print("Response:", response.status_code, response.text)
        except Exception as e:
            print("Güncelleme hatası:", e)

    def urun_sil(self,ID):
        try:
            url=f'http://127.0.0.1:8000/api/delete/{ID}'
            requests.delete(url)
            print(url,'silindi')
        except Exception as e:
            print(e)


    

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = urunGuncelleme(None)
    window.show()
    sys.exit(app.exec_())
