import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests


class AlinanUrunlerService:
    BASE_URL = 'http://127.0.0.1:8000/api/alinan-urun'
    FATURA_EKLEME_URL = f'{BASE_URL}/fatura'

    def __init__(self):
        self.urunler = []

    def FaturayaUrunEkle(self, urun_id, miktar):
        self.urunler.append({'urun_id': urun_id, 'miktar': int(miktar)})

    def fatura_kaydet(self):
        payload = {'urunler': self.urunler}
        try:
            response = requests.post(url=self.FATURA_EKLEME_URL, json=payload)
            response.raise_for_status()  # HTTP hatalarını yakala
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API isteği sırasında hata oluştu: {e}")
            return {'error': str(e)}

    def get_urun_bilgisi(self, urun_id):
        url = f"{self.BASE_URL}/urunler/{urun_id}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Ürün bilgisi alınırken hata oluştu: {e}")
            return {'error': 'Ürün bilgisi alınamadı'}


class FaturaGirisWindow(QtWidgets.QMainWindow):
    """
    Fatura girişi için ana pencere.
    """
    def __init__(self):
        super().__init__()
        self.service = AlinanUrunlerService()
        self.setWindowTitle('Fatura Giriş Yönetimi')
        self.resize(800, 600)
        self.setup_ui()
        
    def setup_ui(self):
        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QtWidgets.QVBoxLayout(central_widget)

        self.statusBar = QtWidgets.QStatusBar()
        self.setStatusBar(self.statusBar)

        # Table View için model
        self.table_model = QtGui.QStandardItemModel(0, 2)
        self.table_model.setHorizontalHeaderLabels(['Ürün ID', 'Miktar'])
        
        self.table_view = QtWidgets.QTableView()
        self.table_view.setModel(self.table_model)
        self.table_view.horizontalHeader().setStretchLastSection(True)
        self.table_view.setStyleSheet("""
            QTableView {
                font-size: 14px;
                gridline-color: #d3d3d3;
            }
            QHeaderView::section {
                background-color: #f0f0f0;
                padding: 4px;
                border: 1px solid #d3d3d3;
            }
        """)
        main_layout.addWidget(self.table_view)

        # Butonlar
        button_layout = QtWidgets.QHBoxLayout()
        self.btn_add_row = QtWidgets.QPushButton("Satır Ekle")
        self.btn_add_row.clicked.connect(self.add_row)

        self.btn_preview = QtWidgets.QPushButton("Faturayı Önizle")
        self.btn_preview.clicked.connect(self.preview_invoice)

        button_layout.addWidget(self.btn_add_row)
        button_layout.addWidget(self.btn_preview)
        main_layout.addLayout(button_layout)
        
        # Stil
        self.btn_add_row.setStyleSheet("background-color: #4CAF50; color: white; padding: 10px; border-radius: 5px;")
        self.btn_preview.setStyleSheet("background-color: #2196F3; color: white; padding: 10px; border-radius: 5px;")

    def add_row(self):
        row_count = self.table_model.rowCount()
        self.table_model.insertRow(row_count)
        self.statusBar.showMessage("Yeni satır eklendi.", 3000)

    def preview_invoice(self):
        self.service.urunler.clear()
        
        for row in range(self.table_model.rowCount()):
            urun_id_item = self.table_model.item(row, 0)
            miktar_item = self.table_model.item(row, 1)
            
            if not urun_id_item or not miktar_item or not urun_id_item.text() or not miktar_item.text():
                self.statusBar.showMessage(f"Hata: Satır {row + 1} boş bırakılamaz.", 5000)
                continue

            try:
                urun_id = int(urun_id_item.text())
                miktar = int(miktar_item.text())
                self.service.FaturayaUrunEkle(urun_id, miktar)
            except ValueError:
                self.statusBar.showMessage(f"Hata: Satır {row + 1} için geçersiz sayı girişi.", 5000)
                return

        if self.service.urunler:
            dialog = FaturaOnizlemeDialog(self.service, self)
            dialog.exec_()
        else:
            self.statusBar.showMessage("Faturada ürün bulunamadı. Lütfen satır ekleyip doldurun.", 5000)


class FaturaOnizlemeDialog(QtWidgets.QDialog):
    def __init__(self, service, parent=None):
        super().__init__(parent)
        self.service = service
        self.setWindowTitle("Fatura Önizleme")
        self.resize(1000, 600)
        self.setup_ui()
        self.fill_invoice_data()

    def setup_ui(self):
        layout = QtWidgets.QVBoxLayout(self)

        self.table_model = QtGui.QStandardItemModel(0, 7)
        self.table_model.setHorizontalHeaderLabels([
            "Ürün ID", "Ürün Adı", "Miktar", "Birim", "Birim Fiyat", "Toplam Fiyat", "Alınan Yer"
        ])

        self.table_view = QtWidgets.QTableView()
        self.table_view.setModel(self.table_model)
        self.table_view.horizontalHeader().setStretchLastSection(True)
        self.table_view.setStyleSheet("font-size: 12px;")
        layout.addWidget(self.table_view)

        self.label_total = QtWidgets.QLabel("Toplam: 0.00 TL")
        self.label_total.setStyleSheet("font-size: 18px; font-weight: bold; margin-top: 10px;")
        layout.addWidget(self.label_total, alignment=QtCore.Qt.AlignRight)

        button_layout = QtWidgets.QHBoxLayout()
        self.btn_save = QtWidgets.QPushButton("Faturayı Kaydet")
        self.btn_save.clicked.connect(self.save_invoice)
        self.btn_save.setStyleSheet("background-color: #007BFF; color: white; padding: 10px; border-radius: 5px;")
        button_layout.addStretch()
        button_layout.addWidget(self.btn_save)
        layout.addLayout(button_layout)

    def fill_invoice_data(self):
        self.parent().statusBar.showMessage("Fatura bilgileri alınıyor...", 0)
        self.table_model.setRowCount(0)
        total = 0.0

        for item in self.service.urunler:
            urun_id = item["urun_id"]
            miktar = item["miktar"]

            urun_bilgisi = self.service.get_urun_bilgisi(urun_id)
            
            if 'error' in urun_bilgisi:
                urun_adi, birim, birim_fiyat, alinan_yer = "Bulunamadı", "", 0.0, "Bulunamadı"
            else:
                urun_adi = urun_bilgisi.get("isim", "Bilinmiyor")
                birim = urun_bilgisi.get("birim", "")
                birim_fiyat = float(urun_bilgisi.get("birim_fiyat", 0))
                alinan_yer = urun_bilgisi.get("alinan_yer", {}).get("Satici_ismi", "")
            
            current_total_price = birim_fiyat * miktar
            total += current_total_price

            row = self.table_model.rowCount()
            self.table_model.insertRow(row)
            self.table_model.setItem(row, 0, QtGui.QStandardItem(str(urun_id)))
            self.table_model.setItem(row, 1, QtGui.QStandardItem(urun_adi))
            self.table_model.setItem(row, 2, QtGui.QStandardItem(str(miktar)))
            self.table_model.setItem(row, 3, QtGui.QStandardItem(birim))
            self.table_model.setItem(row, 4, QtGui.QStandardItem(f"{birim_fiyat:.2f}"))
            self.table_model.setItem(row, 5, QtGui.QStandardItem(f"{current_total_price:.2f}"))
            self.table_model.setItem(row, 6, QtGui.QStandardItem(alinan_yer))
            
            # UI'ın donmasını engellemek için
            QtWidgets.QApplication.processEvents()

        self.label_total.setText(f"Toplam: {total:.2f} TL")
        self.parent().statusBar.showMessage("Fatura önizlemesi hazır.", 3000)


    def save_invoice(self):
        self.parent().statusBar.showMessage("Fatura kaydediliyor...", 0)
        response = self.service.fatura_kaydet()
        
        if 'error' in response:
            QtWidgets.QMessageBox.critical(self, "Hata", f"Fatura kaydedilemedi: {response['error']}")
            self.parent().statusBar.showMessage("Fatura kaydetme işlemi başarısız.", 5000)
        else:
            QtWidgets.QMessageBox.information(self, "Başarılı", "Fatura başarıyla kaydedildi.")
            self.parent().statusBar.showMessage("Fatura başarıyla kaydedildi.", 5000)
            self.accept()


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = FaturaGirisWindow()
    window.show()
    sys.exit(app.exec_())