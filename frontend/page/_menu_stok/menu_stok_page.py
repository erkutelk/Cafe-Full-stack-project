import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests
import json

class MenuStokMain(QtWidgets.QWidget):
    """
    Menü Stok Yönetimi için ana pencere sınıfı.
    """
    PENCERE_ISMI = 'Cafe Stok Yönetimi'
    PENCERE_BOYUT = (100, 100, 1600, 1000)

    def __init__(self):
        super().__init__()
        self.MenuStok = MenuStokService()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        
        # Ana düzeni oluştur
        self.main_layout = QtWidgets.QVBoxLayout(self)
        self.main_layout.setContentsMargins(50, 50, 50, 50)
        self.main_layout.setSpacing(40)

        # UI'ı kur
        self.setup_ui()
        self.apply_stylesheet()
        
        # Verileri ilk yükleme
        self.load_data()
        
        # Verileri 60 saniyede bir güncellemek için zamanlayıcı
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.load_data)
        self.timer.start(60000)

    def setup_ui(self):
        """Pencere arayüzünü oluşturur."""
        
        # Başlık ve kontrol butonu
        header_widget = QtWidgets.QWidget()
        header_layout = QtWidgets.QHBoxLayout(header_widget)
        header_layout.setContentsMargins(0, 0, 0, 0)
        
        title_label = QtWidgets.QLabel('Stok Yönetimi')
        title_label.setObjectName("titleLabel")
        header_layout.addWidget(title_label)
        header_layout.addStretch()

        refresh_button = QtWidgets.QPushButton("Yenile")
        refresh_button.setObjectName("refreshButton")
        refresh_button.clicked.connect(self.load_data)
        header_layout.addWidget(refresh_button)
        
        self.main_layout.addWidget(header_widget)

        # Ana içerik alanı
        content_container = QtWidgets.QWidget()
        content_container.setObjectName("contentContainer")
        content_layout = QtWidgets.QHBoxLayout(content_container)
        content_layout.setSpacing(25)
        
        # Sol taraf: Tüm Stoklar Tablosu
        all_stock_panel = QtWidgets.QFrame()
        all_stock_panel.setObjectName("panel")
        all_stock_layout = QtWidgets.QVBoxLayout(all_stock_panel)
        all_stock_layout.setSpacing(15)
        
        all_stock_title = QtWidgets.QLabel('Tüm Ürünlerin Stoğu')
        all_stock_title.setObjectName("sectionTitle")
        all_stock_layout.addWidget(all_stock_title)
        
        self.all_stock_table = QtWidgets.QTableWidget()
        self.all_stock_table.setObjectName("allStockTable")
        self.all_stock_table.setColumnCount(5)
        self.all_stock_table.setHorizontalHeaderLabels(['Ürün Adı', 'Miktar', 'Kategori', 'Fiyat', 'Durum'])

        self.all_stock_table.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        self.all_stock_table.horizontalHeader().setStretchLastSection(True)
        self.all_stock_table.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        all_stock_layout.addWidget(self.all_stock_table)
        
        self.all_stock_table.itemDoubleClicked.connect(self.on_item_double_clicked)#Çift tıklayınca çalışsın
        
        content_layout.addWidget(all_stock_panel, 3)

        # Sağ taraf: Özet ve Tükenmeye Yakın Ürünler
        summary_panel = QtWidgets.QFrame()
        summary_panel.setObjectName("panel")
        summary_layout = QtWidgets.QVBoxLayout(summary_panel)
        summary_layout.setSpacing(20)

        # Özet bölümü
        summary_title = QtWidgets.QLabel("Stok Özeti")
        summary_title.setObjectName("sectionTitle")
        summary_layout.addWidget(summary_title)
        
        self.total_items_label = QtWidgets.QLabel("Toplam Ürün: 0")
        self.total_items_label.setObjectName("summaryLabel")
        self.low_stock_label = QtWidgets.QLabel("Tükenmeye Yakın: 0")
        self.low_stock_label.setObjectName("summaryLabelWarning")
        
        summary_layout.addWidget(self.total_items_label)
        summary_layout.addWidget(self.low_stock_label)
        
        summary_layout.addStretch()
        
        content_layout.addWidget(summary_panel, 1)

        self.main_layout.addWidget(content_container)

    def apply_stylesheet(self):
        """Uygulamaya minimalist ve şık bir stil uygular."""
        style = """
        QWidget {
            background-color: #F8F9FA;
            color: #495057;
            font-family: 'Inter', 'Helvetica', sans-serif;
            font-size: 15px;
        }

        #titleLabel {
            font-size: 48px;
            font-weight: 700;
            color: #212529;
            margin-bottom: 20px;
        }

        #sectionTitle {
            font-size: 26px;
            font-weight: 600;
            color: #495057;
            border-bottom: 2px solid #e9ecef;
            padding-bottom: 10px;
        }
        """
        self.setStyleSheet(style)

    def load_data(self):        
        all_stock_data = self.MenuStok.tum_stok()
        low_stock_data = self.MenuStok.tukenmeye_yakin().get('data', [])

        # Özet etiketlerini güncelle
        self.total_items_label.setText(f"Toplam Ürün: {len(all_stock_data)}")
        self.low_stock_label.setText(f"Tükenmeye Yakın: {len(low_stock_data)}")

        # Tüm stok verilerini tabloya ekle
        self.all_stock_table.setRowCount(len(all_stock_data))
        for row, item in enumerate(all_stock_data):
            urun = item['Menu_Urun_ID']
            urun_id = urun['id'] 
            urun_adi = urun['isim']
            stok_miktari = item['Stok']
            kategori = urun['kategori']['kategoriName']
            fiyat = urun['fiyat']
            durum = "Aktif" if urun['durum'] else "Pasif"

            # ID'yi ilk hücreye gizli data olarak ekle
            urun_item = QtWidgets.QTableWidgetItem(urun_adi)
            urun_item.setData(QtCore.Qt.UserRole, urun_id)

            self.all_stock_table.setItem(row, 0, urun_item)
            self.all_stock_table.setItem(row, 1, QtWidgets.QTableWidgetItem(str(stok_miktari)))
            self.all_stock_table.setItem(row, 2, QtWidgets.QTableWidgetItem(kategori))
            self.all_stock_table.setItem(row, 3, QtWidgets.QTableWidgetItem(f"{fiyat} ₺"))
            self.all_stock_table.setItem(row, 4, QtWidgets.QTableWidgetItem(durum))

            # Hücre hizalama
            self.all_stock_table.item(row, 0).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.all_stock_table.item(row, 1).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter | QtCore.Qt.AlignmentFlag.AlignRight)
            self.all_stock_table.item(row, 2).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.all_stock_table.item(row, 3).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter | QtCore.Qt.AlignmentFlag.AlignRight)
            self.all_stock_table.item(row, 4).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

    def on_item_double_clicked(self, item):
        from page._menu_stok.stok_guncelle_page import Stok_Guncelle
        row = item.row()
        urun_item = self.all_stock_table.item(row, 0)# Buradaki tabloyu alsın
        urun_id = urun_item.data(QtCore.Qt.UserRole)

        # Çift tıkladığımda pencere gözüksün
        self.deger=Stok_Guncelle(urun_id)
        self.deger.show()

        print("Seçilen ürün ID:", urun_id)


class MenuStokService:
    """API'den menü stok verilerini çeken servis sınıfı."""
    def tum_stok(self):
        """Tüm stok verilerini döndürür."""
        try:
            url = 'http://127.0.0.1:8000/stok/'
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API'den veri alınırken hata oluştu: {e}")
            return []

    def tukenmeye_yakin(self):
        """Tükenmeye yakın stok verilerini döndürür."""
        try:
            url = 'http://127.0.0.1:8000/stok-tukenmeye-yakin/'
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API'den veri alınırken hata oluştu: {e}")
            return {'data': []}
        
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuStokMain()
    window.show()
    sys.exit(app.exec_())
