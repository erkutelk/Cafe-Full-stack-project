import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests
import json

class MenuStokService:
    """API'den menü stok verilerini çeken servis sınıfı."""
    def tum_stok(self):
        """Tüm stok verilerini döndürür."""
        try:
            url = 'http://127.0.0.1:8000/stok/'
            response = requests.get(url, timeout=5)
            response.raise_for_status()  # HTTP hataları için istisna oluştur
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

class MenuStokMain(QtWidgets.QWidget):
    """
    Menü Stok Yönetimi için ana pencere sınıfı.
    Bu sınıf, minimalist ve modern bir UI'a sahiptir.
    Veriler API'den çekilir ve kullanıcıya düzenli bir şekilde sunulur.
    """
    PENCERE_ISMI = 'Menü Stok'
    PENCERE_BOYUT = (100, 100, 1200, 800)

    def __init__(self):
        super().__init__()
        self.MenuStok = MenuStokService()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        
        # Ana düzeni oluştur
        self.main_layout = QtWidgets.QVBoxLayout(self)
        self.main_layout.setContentsMargins(40, 40, 40, 40)
        self.main_layout.setSpacing(30)

        # UI'ı kur
        self.setup_ui()
        self.apply_stylesheet()
        
        # Verileri ilk yükleme
        self.load_data()
        
        # Verileri 60 saniyede bir güncellemek için zamanlayıcı
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.load_data)
        self.timer.start(60000) # 60 saniye = 60000 ms

    def setup_ui(self):
        """Pencere arayüzünü oluşturur."""
        
        # Başlık etiketi
        title_label = QtWidgets.QLabel('Menü Stok Paneli')
        title_label.setObjectName("titleLabel")
        self.main_layout.addWidget(title_label, alignment=QtCore.Qt.AlignmentFlag.AlignHCenter)

        # Ana konteyner (Neumorphism etkisi için)
        container = QtWidgets.QWidget()
        container.setObjectName("mainContainer")
        container_layout = QtWidgets.QHBoxLayout(container)
        container_layout.setSpacing(30)

        # Sol bölüm: Tüm stok
        left_panel = QtWidgets.QWidget()
        left_panel.setObjectName("panel")
        left_layout = QtWidgets.QVBoxLayout(left_panel)
        
        all_stock_title = QtWidgets.QLabel('Tüm Stok Bilgileri')
        all_stock_title.setObjectName("sectionTitle")
        left_layout.addWidget(all_stock_title, alignment=QtCore.Qt.AlignmentFlag.AlignHCenter)
        
        self.all_stock_table = QtWidgets.QTableWidget()
        self.all_stock_table.setObjectName("allStockTable")
        self.all_stock_table.setColumnCount(2)
        self.all_stock_table.setHorizontalHeaderLabels(['Ürün Adı', 'Miktar'])
        self.all_stock_table.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        self.all_stock_table.horizontalHeader().setStretchLastSection(True)
        self.all_stock_table.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        left_layout.addWidget(self.all_stock_table)

        container_layout.addWidget(left_panel, 2) # Daha geniş

        # Sağ bölüm: Tükenmeye yakın ürünler
        right_panel = QtWidgets.QWidget()
        right_panel.setObjectName("panel_warning")
        right_layout = QtWidgets.QVBoxLayout(right_panel)

        low_stock_title_container = QtWidgets.QWidget()
        low_stock_title_container_layout = QtWidgets.QHBoxLayout(low_stock_title_container)
        low_stock_title_container_layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        low_stock_title_container_layout.setSpacing(10)

        low_stock_icon = QtWidgets.QLabel("⚠️") # Dikkat çekici ikon
        low_stock_icon.setObjectName("lowStockIcon")
        low_stock_title_container_layout.addWidget(low_stock_icon)
        
        low_stock_title = QtWidgets.QLabel('Tükenmeye Yakın Ürünler')
        low_stock_title.setObjectName("sectionTitleWarning")
        low_stock_title_container_layout.addWidget(low_stock_title)
        right_layout.addWidget(low_stock_title_container)
        
        self.low_stock_table = QtWidgets.QTableWidget()
        self.low_stock_table.setObjectName("lowStockTable")
        self.low_stock_table.setColumnCount(2)
        self.low_stock_table.setHorizontalHeaderLabels(['Ürün Adı', 'Kalan Stok'])
        self.low_stock_table.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        self.low_stock_table.horizontalHeader().setStretchLastSection(True)
        self.low_stock_table.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        right_layout.addWidget(self.low_stock_table)

        container_layout.addWidget(right_panel, 1) # Daha dar

        self.main_layout.addWidget(container)

    def apply_stylesheet(self):
        """Uygulamaya modern, beyaz tonlarında bir stil uygular."""
        style = """
        QWidget {
            background-color: #F0F2F5; /* Açık gri arka plan */
            color: #333333; /* Koyu yazı rengi */
            font-family: 'Poppins', 'Segoe UI', 'Helvetica', sans-serif;
            font-size: 14px;
        }

        #titleLabel {
            font-size: 48px;
            font-weight: bold;
            color: #212121;
            margin-bottom: 20px;
        }

        #sectionTitle {
            font-size: 24px;
            font-weight: 600;
            color: #424242;
        }
        
        #sectionTitleWarning {
            font-size: 24px;
            font-weight: 600;
            color: #D32F2F; /* Kırmızı uyarı rengi */
        }
        
        #lowStockIcon {
            font-size: 24px;
            margin-right: 5px;
        }

        #mainContainer {
            background-color: #FFFFFF;
            border-radius: 20px;
            padding: 25px;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.08); /* Yumuşak ve belirgin gölge */
        }

        #panel {
            background-color: #F8F9FA;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
        }
        
        #panel_warning {
            background-color: #FBEAEA; /* Çok açık kırmızı arka plan */
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            border: 1px solid #FFCDD2;
        }

        QTableWidget {
            background-color: #FFFFFF;
            border: none;
            border-radius: 10px;
            gridline-color: #EEEEEE;
            selection-background-color: #E0EFFF; /* Açık mavi vurgu */
            selection-color: #333333;
            color: #333333;
        }
        
        QTableWidget::item {
            padding: 8px;
            border-bottom: 1px solid #EEEEEE;
        }
        
        QTableWidget::item:selected {
            font-weight: 500;
        }
        
        QTableWidget::item:last-child {
            border-bottom: none;
        }
        
        QHeaderView::section {
            background-color: #F8F9FA;
            color: #555555;
            padding: 12px;
            border: none;
            font-weight: bold;
            text-transform: uppercase;
        }
        """
        self.setStyleSheet(style)

    def load_data(self):
        """API'den verileri çeker ve tabloya yükler."""
        print("Veriler yenileniyor...")
        
        # Tüm stok verilerini al ve tabloya ekle
        all_stock_data = self.MenuStok.tum_stok()
        self.all_stock_table.setRowCount(len(all_stock_data))
        for row, item in enumerate(all_stock_data):
            urun_adi = item['Menu_Urun_ID']['isim']
            stok_miktari = item['Stok']
            
            self.all_stock_table.setItem(row, 0, QtWidgets.QTableWidgetItem(urun_adi))
            self.all_stock_table.setItem(row, 1, QtWidgets.QTableWidgetItem(str(stok_miktari)))
            self.all_stock_table.item(row, 0).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.all_stock_table.item(row, 1).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter | QtCore.Qt.AlignmentFlag.AlignRight)

        # Tükenmeye yakın verileri al ve tabloya ekle
        low_stock_data = self.MenuStok.tukenmeye_yakin().get('data', [])
        self.low_stock_table.setRowCount(len(low_stock_data))
        for row, item in enumerate(low_stock_data):
            urun_adi = item['Menu_Urun_ID']['isim']
            stok_miktari = item['Stok']
            
            self.low_stock_table.setItem(row, 0, QtWidgets.QTableWidgetItem(urun_adi))
            self.low_stock_table.setItem(row, 1, QtWidgets.QTableWidgetItem(str(stok_miktari)))
            
            # Uyarı satırlarını vurgula
            for col in range(2):
                self.low_stock_table.item(row, col).setForeground(QtGui.QColor("#D32F2F")) # Koyu kırmızı yazı
                self.low_stock_table.item(row, col).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.low_stock_table.item(row, 1).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter | QtCore.Qt.AlignmentFlag.AlignRight)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuStokMain()
    window.show()
    sys.exit(app.exec_())
