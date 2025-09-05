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

class MenuStokMain(QtWidgets.QWidget):
    """
    Menü Stok Yönetimi için ana pencere sınıfı.
    Bu sınıf, minimalist ve şık bir kafe yönetim paneli sunar.
    Veriler API'den çekilir ve kullanıcıya modern bir şekilde sunulur.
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
        
        #contentContainer {
            background-color: #FFFFFF;
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.05);
        }

        #panel {
            background-color: #F8F9FA;
            border-radius: 15px;
            padding: 25px;
            border: 1px solid #dee2e6;
        }

        QTableWidget {
            background-color: #FFFFFF;
            border: 1px solid #dcdfe6;
            border-radius: 12px;
            gridline-color: #e9ecef;
            selection-background-color: #eef2ff;
            selection-color: #212529;
            padding: 5px;
        }
        
        QTableWidget::item {
            padding: 12px;
            border-bottom: 1px solid #e9ecef;
        }
        
        QHeaderView::section {
            background-color: #e9ecef;
            color: #6c757d;
            padding: 15px;
            border: none;
            font-weight: bold;
        }
        
        QScrollBar:vertical {
            border: none;
            background: #e9ecef;
            width: 10px;
            margin: 0px 0 0px 0;
            border-radius: 5px;
        }
        QScrollBar::handle:vertical {
            background: #adb5bd;
            border-radius: 5px;
            min-height: 20px;
        }
        
        #summaryLabel {
            font-size: 20px;
            font-weight: 500;
            color: #495057;
            padding: 10px;
            border-radius: 8px;
            border: 1px solid #ced4da;
        }
        
        #summaryLabelWarning {
            font-size: 20px;
            font-weight: 500;
            color: #e03131;
            background-color: #fff5f5;
            padding: 10px;
            border-radius: 8px;
            border: 1px solid #e03131;
        }
        
        #refreshButton {
            background-color: #4CAF50;
            color: white;
            padding: 12px 25px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 16px;
            border: none;
        }
        #refreshButton:hover {
            background-color: #43a047;
        }
        """
        self.setStyleSheet(style)

    def load_data(self):
        """API'den verileri çeker ve tabloya yükler."""
        print("Veriler yenileniyor...")
        
        all_stock_data = self.MenuStok.tum_stok()
        low_stock_data = self.MenuStok.tukenmeye_yakin().get('data', [])

        # Özet etiketlerini güncelle
        self.total_items_label.setText(f"Toplam Ürün: {len(all_stock_data)}")
        self.low_stock_label.setText(f"Tükenmeye Yakın: {len(low_stock_data)}")

        # Tüm stok verilerini tabloya ekle
        self.all_stock_table.setRowCount(len(all_stock_data))
        for row, item in enumerate(all_stock_data):
            urun = item['Menu_Urun_ID']
            urun_adi = urun['isim']
            stok_miktari = item['Stok']
            kategori = urun['kategori']['kategoriName']
            fiyat = urun['fiyat']
            durum = "Aktif" if urun['durum'] else "Pasif"

            self.all_stock_table.setItem(row, 0, QtWidgets.QTableWidgetItem(urun_adi))
            self.all_stock_table.setItem(row, 1, QtWidgets.QTableWidgetItem(str(stok_miktari)))
            self.all_stock_table.setItem(row, 2, QtWidgets.QTableWidgetItem(kategori))
            self.all_stock_table.setItem(row, 3, QtWidgets.QTableWidgetItem(f"{fiyat} ₺"))
            self.all_stock_table.setItem(row, 4, QtWidgets.QTableWidgetItem(durum))

            # Tükenmeye yakın olanları vurgula
            if item in low_stock_data:
                for col in range(5):
                    self.all_stock_table.item(row, col).setBackground(QtGui.QColor("#fff5f5"))
                    self.all_stock_table.item(row, col).setForeground(QtGui.QColor("#e03131"))

            # Hücre hizalama
            self.all_stock_table.item(row, 0).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.all_stock_table.item(row, 1).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter | QtCore.Qt.AlignmentFlag.AlignRight)
            self.all_stock_table.item(row, 2).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.all_stock_table.item(row, 3).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter | QtCore.Qt.AlignmentFlag.AlignRight)
            self.all_stock_table.item(row, 4).setTextAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuStokMain()
    window.show()
    sys.exit(app.exec_())
