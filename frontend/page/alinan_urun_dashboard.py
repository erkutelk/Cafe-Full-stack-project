import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests
import datetime

class AlinanUrunlerDashboard(QtWidgets.QWidget):
    PENCERE_ISMI = 'Cafe Gider Takibi'
    PENCERE_BOYUT = (100, 100, 1200, 800)

    def __init__(self, item=None):
        super().__init__()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        self.set_style()
        self.init_ui()
        self.load_data()

    def set_style(self):
        self.setStyleSheet("""
            QWidget {
                background-color: transparent;
                font-family: 'Segoe UI', sans-serif;
            }
            QLabel {
                color: #333;
            }
            QPushButton#addButton {
                background-color: #4CAF50;
                color: white;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton#addButton:hover {
                background-color: #45a049;
            }
            QFrame#card {
                background-color: #ffffff;
                border-radius: 12px;
                border: 1px solid #e0e0e0;
            }
            QTableWidget {
                background-color: #ffffff;
                alternate-background-color: #f9f9f9;
                gridline-color: #e0e0e0;
                border: 1px solid #e0e0e0;
                border-radius: 12px;
            }
            QHeaderView::section {
                background-color: #5A5A82;
                color: white;
                font-weight: bold;
                padding: 8px;
                border: 1px solid #E0E0E0;
            }
        """)

    def init_ui(self):
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(30, 30, 30, 30)

        header_layout = QtWidgets.QHBoxLayout()
        title_label = QtWidgets.QLabel("Alınan Ürünler Yönetim Paneli ☕")
        title_label.setStyleSheet("font-size: 30px; font-weight: bold; color: #5A5A82;")
        header_layout.addWidget(title_label)
        header_layout.addStretch()

        self.add_product_btn = QtWidgets.QPushButton("Yeni Ürün Ekle")
        self.add_product_btn.setObjectName("addButton")
        self.add_product_btn.setFixedSize(200, 45)
        self.add_product_btn.clicked.connect(self.add_new_product)

        self.alinan_yer_ekleme = QtWidgets.QPushButton("Yeni Alınan Yer Ekle") 
        self.alinan_yer_ekleme.setObjectName("addButton") 
        self.alinan_yer_ekleme.setFixedSize(200, 45)

        header_layout.addWidget(self.add_product_btn)
        header_layout.addWidget(self.alinan_yer_ekleme)
        
        main_layout.addLayout(header_layout)
        self.alinan_yer_ekleme.clicked.connect(self.alinan_yer_ekle)
        raporlar = self.alinan_urun_giderler()
        cards_layout = QtWidgets.QHBoxLayout()
        cards_layout.setSpacing(20)
        cards_layout.addWidget(self._create_summary_card("Günlük Toplam Harcama", f"{raporlar.get('gunlukHarcalama', 0):.2f} ₺", "#0078d7"))
        cards_layout.addWidget(self._create_summary_card("Bu Ay Toplam Harcama", f"{raporlar.get('AylıkHarcanan', 0):.2f} ₺", "#e91e63"))
        cards_layout.addWidget(self._create_summary_card("Aylık Ortalama Harcama", f"{raporlar.get('ortalama', 0):.2f} ₺", "#ff9800"))
        main_layout.addLayout(cards_layout)

        self.table = QtWidgets.QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "İsim", "Miktar", "Birim", "Birim Fiyat", "Toplam Fiyat", "Tarih", "Alınan Yer"
        ])
        
        self.table.setAlternatingRowColors(True)
        self.table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QtWidgets.QTableView.SelectRows)
        self.table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        main_layout.addWidget(self.table)

    def _create_summary_card(self, title, value, color):
        frame = QtWidgets.QFrame()
        frame.setObjectName("card")
        frame.setFixedSize(350, 150)
        vbox = QtWidgets.QVBoxLayout(frame)
        vbox.setAlignment(QtCore.Qt.AlignCenter)

        title_label = QtWidgets.QLabel(title)
        title_label.setAlignment(QtCore.Qt.AlignCenter)
        title_label.setStyleSheet("font-weight: bold; font-size: 16px; color: #555;")
        vbox.addWidget(title_label)

        value_label = QtWidgets.QLabel(value)
        value_label.setAlignment(QtCore.Qt.AlignCenter)
        value_label.setStyleSheet(f"font-size: 32px; font-weight: bold; color: {color}; margin-top: 10px;")
        vbox.addWidget(value_label)
        return frame

    def load_data(self):
        try:
            alinanUrunService = AlinanUrunlerService()
            data = alinanUrunService.AlinanUrunlerTamami()
            self.table.setRowCount(len(data))
            for row, item in enumerate(data):
                self.table.setItem(row, 0, QtWidgets.QTableWidgetItem(str(item.get("id", ""))))
                self.table.setItem(row, 1, QtWidgets.QTableWidgetItem(item.get("isim", "")))
                self.table.setItem(row, 2, QtWidgets.QTableWidgetItem(str(item.get("miktar", ""))))
                self.table.setItem(row, 3, QtWidgets.QTableWidgetItem(item.get("birim", "")))
                self.table.setItem(row, 4, QtWidgets.QTableWidgetItem(str(item.get("birim_fiyat", ""))))
                self.table.setItem(row, 5, QtWidgets.QTableWidgetItem(str(item.get("toplam_fiyat", ""))))
                self.table.setItem(row, 6, QtWidgets.QTableWidgetItem(item.get("tarih", "")))
                alinan_yer = item.get("alinan_yer", {}).get("Satici_ismi", "")
                self.table.setItem(row, 7, QtWidgets.QTableWidgetItem(alinan_yer))
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Hata", "Veri yüklenirken bir sorun oluştu. Lütfen sunucunun çalıştığından emin olun.")

    def alinan_urun_giderler(self):
        try:
            DashBoard_bilgiler = AlinanUrunlerService()
            deger = DashBoard_bilgiler.GunlukToplamFatura()
            bugun = datetime.datetime.today()
            gunluk = bugun.strftime("%Y-%m-%d")
            yil_ay = bugun.strftime("%Y-%m")

            gunluk_harcanan, aylik_harcanan = 0, 0
            gunler = []

            for a in deger:
                tarih = a.get('tarih')
                if tarih == gunluk:
                    gunluk_harcanan += float(a.get('günlük_toplam', 0))
                if tarih and tarih.startswith(yil_ay):
                    aylik_harcanan += float(a.get('günlük_toplam', 0))
                    gunler.append(tarih)
            
            ortalama = aylik_harcanan / len(set(gunler)) if gunler else 0
            return {
                'gunlukHarcalama': round(gunluk_harcanan, 2),
                'AylıkHarcanan': round(aylik_harcanan, 2),
                'ortalama': round(ortalama, 2)
            }
        except Exception as e:
            return {'gunlukHarcalama': 0, 'AylıkHarcanan': 0, 'ortalama': 0}


    def add_new_product(self):
        import sys, os
        sys.path.append(os.path.dirname(os.path.abspath(__file__)))
        from alinan_urun_ekleme_page import AlinanUrunler
        try:
            self.yeni_urun_penceresi = AlinanUrunler()
            self.yeni_urun_penceresi.show()
        except Exception as e:
            print(e)
            QtWidgets.QMessageBox.critical(self, "Hata", f"Pencere açılamadı: {e}")
            
    def alinan_yer_ekle(self):
        from alinan_yer_ekleme import AlinanYerEkle
        self.deger=AlinanYerEkle()
        self.deger.show()
        


class AlinanUrunlerService:
    TUM_URUNLER = 'http://127.0.0.1:8000/api/alinan-urun/urunler'
    FATURALAR = 'http://127.0.0.1:8000/api/alinan-urun/urunler/gunluk-toplam-fatura'
    FATURALAR_EKLEME='http://127.0.0.1:8000/api/alinan-urun/fatura'

    def AlinanUrunlerTamami(self):
        try:
            response = requests.get(self.TUM_URUNLER)
            response.raise_for_status()
            self.FaturaGiris(1,5,1)
            self.FaturaGiris(1,2,1)
            self.FaturaGiris(1,3,1)
            self.FaturaGiris(1,1,1)
            return response.json()
        except requests.exceptions.RequestException as e:
            return []
        except ValueError:
            return []

    def GunlukToplamFatura(self):
        try:
            response = requests.get(self.FATURALAR)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return []
        except ValueError:
            return []
    
    def FaturaGiris(self,urun_id,miktar,alinan_yer_id):
        liste=[]
        url=self.FATURALAR_EKLEME
        data={"urunler": [
            {"urun_id": urun_id, "miktar": miktar, "alinan_yer_id": int(alinan_yer_id)},
            ]
        }
        # requests.post(url=url,data=liste)
        liste.append(data)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = AlinanUrunlerDashboard()
    window.show()
    sys.exit(app.exec_())