import sys
from PyQt5 import QtWidgets
import requests

class MasaHomeServis:
    MASA_LIST = 'http://127.0.0.1:8000/api/siparis-olusturma/masa-list/'

    def MasaList(self):
        try:
            response = requests.get(url=self.MASA_LIST)
            return response.json()
        except:
            return []  # hata durumunda boş liste dön


class MasaHome(QtWidgets.QWidget):
    PENCERE_ISMI = 'Masa'
    PENCERE_BOYUT = (100, 100, 1600, 1000)

    def __init__(self):
        super().__init__()
        self.secilen_idler = []

        self.servis = MasaHomeServis()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)

        # Ana layout
        self.main_layout = QtWidgets.QVBoxLayout(self)

        # Butonlar için layout
        buton_layout = QtWidgets.QHBoxLayout()
        self.yeni_masa_ekle = QtWidgets.QPushButton('Masa Ekle', self)
        self.yeni_masa_ekle.setFixedWidth(200)
        self.yeni_masa_ekle.clicked.connect(self.masa_ekle_fun)

        self.secilen_id_sil = QtWidgets.QPushButton('Masa Sil', self)
        self.secilen_id_sil.setFixedWidth(200)
        self.secilen_id_sil.clicked.connect(self.masa_sil)

        buton_layout.addWidget(self.yeni_masa_ekle)
        buton_layout.addWidget(self.secilen_id_sil)
        buton_layout.addStretch()  # butonların sola yaslanması için

        self.main_layout.addLayout(buton_layout)

        # Masalar için scroll alanı
        scroll_area = QtWidgets.QScrollArea(self)
        scroll_area.setWidgetResizable(True)
        scroll_content = QtWidgets.QWidget()
        self.masa_layout = QtWidgets.QHBoxLayout(scroll_content)
        scroll_area.setWidget(scroll_content)
        self.main_layout.addWidget(scroll_area)

        # Masaları ekle
        self.masa_groupbox_ekle()

    def masa_groupbox_ekle(self):
        for a in self.servis.MasaList():
            group_box = QtWidgets.QGroupBox(f"")
            group_box.setStyleSheet('background-color:#8b8b8b; border-radius:12px;')

            group_layout = QtWidgets.QVBoxLayout()

            combobox = QtWidgets.QCheckBox(self)
            combobox.setProperty("masa_id", a['id'])
            combobox.stateChanged.connect(self.checkbox_degisti)

            label = QtWidgets.QLabel(f"Durum: {a['durum']}")
            masa_label = QtWidgets.QLabel(f"Masa Numarası: {a['masaNumarası']}")
            masa_label.resize(200,200)


            button_detay = QtWidgets.QPushButton('Detay')
            button_detay.setStyleSheet('background-color:white;')
            button_detay.setMaximumHeight(50)
            button_detay.clicked.connect(lambda checked, num=a['masaNumarası']: self.button_connect(num))

            button_guncelle = QtWidgets.QPushButton('Güncelle')
            button_guncelle.setStyleSheet('background-color:white;')
            button_guncelle.setMaximumHeight(50)

            group_layout.addWidget(combobox)
            group_layout.addWidget(label)
            group_layout.addWidget(masa_label)
            group_layout.addWidget(button_detay)
            group_layout.addWidget(button_guncelle)

            group_box.setLayout(group_layout)
            group_box.setMinimumSize(150, 100)
            group_box.setMaximumSize(300, 200)

            self.masa_layout.addWidget(group_box)

    def checkbox_degisti(self, state):
        checkbox = self.sender()
        masa_id = checkbox.property("masa_id")
        if state == 2:
            print(f"Masa {masa_id} işaretlendi")
            self.secilen_idler.append(masa_id)
        else:
            print(f"Masa {masa_id} işareti kaldırıldı")
            if masa_id in self.secilen_idler:
                self.secilen_idler.remove(masa_id)

    def button_connect(self, numara):
        print(f'--{numara} Butonuna tıklandı')

    def masa_ekle_fun(self):
        from page._masalar.masa_ekle_page import MasaEkle
        self.ekle_pencere = MasaEkle()
        self.ekle_pencere.show()

    def masa_sil(self):
        if not self.secilen_idler:
            QtWidgets.QMessageBox.warning(self, "Uyarı", "Hiç masa seçilmedi!")
            return

        secilen_text = "\n".join([str(a) for a in self.secilen_idler])
        msg = QtWidgets.QMessageBox(self)# Onay penceresi bu şekilde oluşturulyor
        msg.setWindowTitle("Masa Silme Onayı")
        msg.setIcon(QtWidgets.QMessageBox.Question)
        msg.setText(f"Aşağıdaki masaları silmek istiyor musunuz?\n\n{secilen_text}")
        msg.setStandardButtons(QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
        msg.setDefaultButton(QtWidgets.QMessageBox.No)

        sonuc = msg.exec_()#Tıkladığım butonu buradan alıyoruz

        if sonuc == QtWidgets.QMessageBox.Yes:
            for a in self.secilen_idler:
                url = f'http://127.0.0.1:8000/api/siparis-olusturma/masa-sil/{a}'
                response = requests.delete(url=url)
                print(f"Masa {a} silindi -> {response.json()}")
            
            # Silme işlemi bitince listeyi temizle
            self.secilen_idler.clear()
            QtWidgets.QMessageBox.information(self, "Bilgi", "Seçilen masalar silindi.")
        else:
            QtWidgets.QMessageBox.information(self, "Bilgi", "Silme işlemi iptal edildi.")

            


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MasaHome()
    window.show()
    sys.exit(app.exec_())
