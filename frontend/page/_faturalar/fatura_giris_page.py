import sys
from PyQt5 import QtWidgets
import requests


class FaturaGiris(QtWidgets.QWidget):
    PENCERE_ISMI = 'Fatura Giriş'
    PENCERE_BOYUT = (100, 100, 600, 400)

    def __init__(self, item=None):
        super().__init__()
        self.servis = AlinanUrunlerService()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)

        layout = QtWidgets.QVBoxLayout(self)

        self.table = QtWidgets.QTableWidget()
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["Ürün ID", "Miktar"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setStyleSheet("""
            QTableWidget { font-size: 11px; }
            QTableWidget::item { padding: 2px; }
        """)
        self.table.verticalHeader().setDefaultSectionSize(20)  # satır yüksekliği
        layout.addWidget(self.table)

        btn_layout = QtWidgets.QHBoxLayout()

        self.btn_add = QtWidgets.QPushButton("Satır Ekle")
        self.btn_add.clicked.connect(self.satir_ekle)
        btn_layout.addWidget(self.btn_add)

        self.btn_preview = QtWidgets.QPushButton("Faturayı Önizle")
        self.btn_preview.clicked.connect(self.fatura_onizle)
        btn_layout.addWidget(self.btn_preview)

        layout.addLayout(btn_layout)

    def satir_ekle(self):
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QtWidgets.QTableWidgetItem(""))  # Ürün ID
        self.table.setItem(row, 1, QtWidgets.QTableWidgetItem(""))  # Miktar

    def fatura_onizle(self):
        self.servis.FATURADAKI_URUNLER.clear()
        for row in range(self.table.rowCount()):
            urun_id_item = self.table.item(row, 0)
            miktar_item = self.table.item(row, 1)

            if urun_id_item and miktar_item:
                try:
                    urun_id = int(urun_id_item.text())
                    miktar = int(miktar_item.text())
                    self.servis.FaturayaUrunEkle(urun_id, miktar)
                except ValueError:
                    print(f"Geçersiz giriş satır {row+1}")

        dialog = FaturaOnizlemeDialog(self.servis)
        dialog.exec_()


class FaturaOnizlemeDialog(QtWidgets.QDialog):
    def __init__(self, servis):
        super().__init__()
        self.servis = servis
        self.setWindowTitle("Fatura Önizleme")
        self.resize(600, 400)

        layout = QtWidgets.QVBoxLayout(self)

        self.table = QtWidgets.QTableWidget()
        self.table.setStyleSheet("""
            QTableWidget { font-size: 11px; }
            QTableWidget::item { padding: 2px; }
        """)
        self.table.verticalHeader().setDefaultSectionSize(20)  # satır yüksekliği
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "Ürün ID", "Ürün Adı", "Miktar", "Birim", "Birim Fiyat", "Toplam Fiyat", "Alınan Yer"
        ])
        layout.addWidget(self.table)

        self.label_toplam = QtWidgets.QLabel("Toplam: 0 TL")
        layout.addWidget(self.label_toplam)

        btn_kaydet = QtWidgets.QPushButton("Kaydet")
        btn_kaydet.clicked.connect(self.fatura_kaydet)
        layout.addWidget(btn_kaydet)

        self.fatura_doldur()

    def fatura_doldur(self):
        toplam = 0
        self.table.setRowCount(0)

        for urun in self.servis.FATURADAKI_URUNLER:
            urun_id = urun["urun_id"]
            miktar = urun["miktar"]

            url = f"http://127.0.0.1:8000/api/alinan-urun/urunler/{urun_id}"
            try:
                response = requests.get(url)
                if response.status_code == 200:
                    urun_bilgi = response.json()
                    urun_adi = urun_bilgi.get("isim", "Bilinmiyor")
                    birim = urun_bilgi.get("birim", "")
                    birim_fiyat = float(urun_bilgi.get("birim_fiyat", 0))
                    alinan_yer = urun_bilgi.get("alinan_yer", {}).get("Satici_ismi", "")
                else:
                    urun_adi = "Bulunamadı"
                    birim = ""
                    birim_fiyat = 0
                    alinan_yer = ""
            except:
                urun_adi, birim, birim_fiyat, alinan_yer = "Hata", "", 0, ""

            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QtWidgets.QTableWidgetItem(str(urun_id)))
            self.table.setItem(row, 1, QtWidgets.QTableWidgetItem(urun_adi))
            self.table.setItem(row, 2, QtWidgets.QTableWidgetItem(str(miktar)))
            self.table.setItem(row, 3, QtWidgets.QTableWidgetItem(birim))
            self.table.setItem(row, 4, QtWidgets.QTableWidgetItem(f"{birim_fiyat:.2f}"))
            self.table.setItem(row, 5, QtWidgets.QTableWidgetItem(f"{birim_fiyat * miktar:.2f}"))
            self.table.setItem(row, 6, QtWidgets.QTableWidgetItem(alinan_yer))


            toplam += birim_fiyat * miktar

        self.label_toplam.setText(f"Toplam: {toplam:.2f} TL")

    def fatura_kaydet(self):
        self.servis.fatura_kaydet()
        QtWidgets.QMessageBox.information(self, "Başarılı", "Fatura kaydedildi.")
        self.accept()


class AlinanUrunlerService:
    FATURADAKI_URUNLER = []
    FATURALAR_EKLEME = 'http://127.0.0.1:8000/api/alinan-urun/fatura'

    def FaturayaUrunEkle(self, urun_id, miktar):#Burası sadece faturada bulunan ürünleri tutuyor
        data = {'urun_id': urun_id, 'miktar': int(miktar)}
        self.FATURADAKI_URUNLER.append(data)

    def fatura_kaydet(self):
        fatura_gonder_dict = {'urunler': self.FATURADAKI_URUNLER}
        print("Kaydedilecek fatura:", fatura_gonder_dict)

        try:
            response = requests.post(url=self.FATURALAR_EKLEME, json=fatura_gonder_dict)
            print("API cevabı:", response.json())
        except Exception as e:
            print("Hata:", e)


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = FaturaGiris()
    window.show()
    sys.exit(app.exec_())