import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests

class AlinanUrunlerDashboard(QtWidgets.QWidget):
    PENCERE_ISMI = 'Alınan Ürünler Dashboard'
    PENCERE_BOYUT = (100, 100, 1000, 600)

    def __init__(self, item=None):
        super().__init__()
        self.setWindowTitle(AlinanUrunlerDashboard.PENCERE_ISMI)
        self.setGeometry(*AlinanUrunlerDashboard.PENCERE_BOYUT)

        layout = QtWidgets.QVBoxLayout(self)

        raporlar = self.alinan_urun_giderler()
        cards_layout = QtWidgets.QHBoxLayout()
        cards_layout.addWidget(self._create_summary_card("Günlük Toplam", raporlar['gunlukHarcalama']))
        cards_layout.addWidget(self._create_summary_card("Bu Ay Toplam", raporlar['AylıkHarcanan']))
        cards_layout.addWidget(self._create_summary_card("Ortalama Harcama", raporlar['ortalama']))
        layout.addLayout(cards_layout)

        self.table = QtWidgets.QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "İsim", "Miktar", "Birim", "Birim Fiyat", "Toplam Fiyat", "Tarih", "Alınan Yer"
        ])

        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #ffffff;
                alternate-background-color: #f9f9f9;
                gridline-color: #e0e0e0;
                font-family: Segoe UI;
                font-size: 13px;
            }
        """)

        self.table.setAlternatingRowColors(True)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QtWidgets.QTableView.SelectRows)
        self.table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)

        layout.addWidget(self.table)

        self.load_data()

    def _create_summary_card(self, title, value):
        frame = QtWidgets.QFrame()
        frame.setFixedSize(280, 120)
        frame.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border-radius: 12px;
                border: 1px solid #e0e0e0;
            }
        """)
        vbox = QtWidgets.QVBoxLayout(frame)

        label = QtWidgets.QLabel(title)
        label.setAlignment(QtCore.Qt.AlignCenter)
        label.setStyleSheet("font-weight: bold; font-size: 14px; color: #333;")

        value_label = QtWidgets.QLabel(f"{value:.2f} ₺")
        value_label.setAlignment(QtCore.Qt.AlignCenter)
        value_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #0078d7;")

        vbox.addWidget(label)
        vbox.addWidget(value_label)
        return frame

    def load_data(self):
        alinanUrunService=AlinanUrunlerService()
        data=alinanUrunService.AlinanUrunlerTamami()
        self.table.setRowCount(len(data))
        for row, item in enumerate(data):
            self.table.setItem(row, 0, QtWidgets.QTableWidgetItem(str(item.get("id", ""))))
            self.table.setItem(row, 1, QtWidgets.QTableWidgetItem(item.get("isim", "")))
            self.table.setItem(row, 2, QtWidgets.QTableWidgetItem(item.get("miktar", "")))
            self.table.setItem(row, 3, QtWidgets.QTableWidgetItem(item.get("birim", "")))
            self.table.setItem(row, 4, QtWidgets.QTableWidgetItem(item.get("birim_fiyat", "")))
            self.table.setItem(row, 5, QtWidgets.QTableWidgetItem(item.get("toplam_fiyat", "")))
            self.table.setItem(row, 6, QtWidgets.QTableWidgetItem(item.get("tarih", "")))
            alinan_yer = item.get("alinan_yer", {}).get("Satici_ismi", "")
            self.table.setItem(row, 7, QtWidgets.QTableWidgetItem(alinan_yer))

    def alinan_urun_giderler(self):
        DashBoard_bilgiler=AlinanUrunlerService()
        deger=DashBoard_bilgiler.GunlukToplamFatura()
        import datetime
        bugun = datetime.datetime.today()
        gunluk = bugun.strftime("%Y-%m-%d")
        yil_ay = bugun.strftime("%Y-%m")

        gunluk_harcanan, aylik_harcanan = 0, 0

        for a in deger:
            if a['tarih'] == gunluk:
                gunluk_harcanan += float(a['günlük_toplam'])
            if a['tarih'].startswith(yil_ay):
                aylik_harcanan += float(a['günlük_toplam'])

        gunler = [a for a in deger if a['tarih'].startswith(yil_ay)]
        ortalama = aylik_harcanan / len(gunler) if gunler else 0
        return {
            'gunlukHarcalama': round(gunluk_harcanan, 2),
            'AylıkHarcanan': round(aylik_harcanan, 2),
            'ortalama': round(ortalama, 2)
        }

    
class AlinanUrunlerService:
    TUM_URUNLER='http://127.0.0.1:8000/api/alinan-urun/urunler'
    FATURALAR='http://127.0.0.1:8000/api/alinan-urun/urunler/gunluk-toplam-afatura'# Bilerek hatalı girdim düzeltilecek

    def AlinanUrunlerTamami(self):
        response = requests.get(self.TUM_URUNLER)
        try:
            data = response.json()
            return data
        except ValueError:
            print("API boş veya hatalı JSON döndü")
            data = []
            return data
        
    def GunlukToplamFatura(self):
        response = requests.get(self.FATURALAR)
        try:
            deger = response.json()
            return deger
        except ValueError:
            deger = []
        return deger

    


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = AlinanUrunlerDashboard()
    window.show()
    sys.exit(app.exec_())
