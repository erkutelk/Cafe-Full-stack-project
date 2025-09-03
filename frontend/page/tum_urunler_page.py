import sys
import requests
from PyQt5 import QtWidgets, QtCore, QtGui
from page.urun_ekleme_page import urunEkleme 

class SecondWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Café Ops - Menü Yönetimi")
        self.setGeometry(200, 100, 1600, 950)
        self.setStyleSheet("""
            QWidget {
                background-color: #f0f2f5;
                font-family: 'Inter', 'Segoe UI', sans-serif;
                color: #2c3e50;
            }
        """)

        self.layout = QtWidgets.QVBoxLayout(self)
        self.layout.setContentsMargins(80, 60, 80, 60)
        self.layout.setSpacing(40)

        # --- Üst Kontrol Çubuğu (Header) ---
        header_layout = QtWidgets.QHBoxLayout()
        header_layout.setSpacing(20)

        header_label = QtWidgets.QLabel("Menü")
        header_label.setStyleSheet("font-size: 64px; font-weight: 700; color: #1e3a8a;")
        header_layout.addWidget(header_label)

        header_layout.addStretch()

        self.ekleme = QtWidgets.QPushButton("Yeni Ürün Ekle")
        self.ekleme.setFixedSize(250, 60)
        self.ekleme.setStyleSheet("""
            QPushButton {
                background-color: #38a169;
                color: white;
                font-size: 18px;
                font-weight: 600;
                border: none;
                border-radius: 30px;
                padding: 10px 20px;
                transition: background-color 0.3s ease;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            }
            QPushButton:hover {
                background-color: #277950;
            }
            QPushButton:pressed {
                background-color: #1a563b;
            }
        """)
        self.ekleme.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.ekleme.clicked.connect(self.eklemePage)

        header_layout.addWidget(self.ekleme)
        self.layout.addLayout(header_layout)

        # --- İstatistik Kartları (Cards) ---
        card_container = QtWidgets.QHBoxLayout()
        card_container.setSpacing(25)
        aktif_urunler=requests.get('http://127.0.0.1:8000/api/aktif-urunler/').json().get('aktif-urunler',{})
        pasif_urunler=requests.get('http://127.0.0.1:8000/api/pasif-urunler/').json().get('pasif-urunler',{})
        kategori_sayisi=requests.get('http://127.0.0.1:8000/api/kategori-sayisi/').json().get('kategori-sayisi',{})


        toplamUrunSayisi=aktif_urunler+pasif_urunler
        card_container.addWidget(self._create_card("Tüm Ürünler", str(toplamUrunSayisi), "#3b82f6"))
        # card_container.addWidget(self._create_card("En Çok Satan", "35", "#10b981"))
        card_container.addWidget(self._create_card("Kategori Sayısı", str(kategori_sayisi), "#f59e0b"))
        card_container.addWidget(self._create_card("Aktif Ürünler", str(aktif_urunler), "#6366f1"))
        card_container.addWidget(self._create_card("Pasif Ürünler", str(pasif_urunler), "#ef4444"))
        self.layout.addLayout(card_container)

        # --- Arama ve Filtre Bölümü ---
        search_filter_container = QtWidgets.QHBoxLayout()
        search_filter_container.setSpacing(15)

        self.arama = QtWidgets.QLineEdit()
        self.arama.setPlaceholderText("Ürün adına, kategoriye veya ID'ye göre ara...")
        self.arama.setFixedHeight(50)
        self.arama.setStyleSheet("""
            QLineEdit {
                padding: 0 20px;
                border: 1px solid #d1d5db;
                border-radius: 25px;
                font-size: 16px;
                background: white;
                color: #2c3e50;
                box-shadow: inset 0 2px 4px rgba(0,0,0,0.05);
            }
            QLineEdit:focus {
                border: 2px solid #3b82f6;
            }
        """)
        
        self.arama_btn = QtWidgets.QPushButton("Ara")
        self.arama_btn.setFixedSize(140, 50)
        self.arama_btn.setStyleSheet("""
            QPushButton {
                background-color: #4b5563;
                color: white;
                border: none;
                border-radius: 25px;
                font-size: 16px;
                font-weight: 600;
                transition: background-color 0.3s ease;
            }
            QPushButton:hover {
                background-color: #374151;
            }
        """)
        self.arama_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.arama_btn.clicked.connect(self.SearchGetData)
        
        search_filter_container.addWidget(self.arama)
        search_filter_container.addWidget(self.arama_btn)
        self.layout.addLayout(search_filter_container)

        # --- Veri Tablosu ---
        self.table = QtWidgets.QTableWidget()
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: rgba(0, 0, 0, 0); /* Tamamen şeffaf arka plan */
                border: none;
                border-radius: 12px;
                gridline-color: #e5e7eb;
                font-size: 15px;
                selection-background-color: #dbeafe;
                selection-color: #1e3a8a;
                box-shadow: 0 8px 24px rgba(0,0,0,0.06);
            }
            QHeaderView::section {
                background-color: #f9fafb;
                padding: 18px;
                font-weight: 600;
                font-size: 16px;
                border: none;
                border-bottom: 2px solid #e5e7eb;
            }
            QTableWidget::item {
                padding: 12px;
            }
        """)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QtWidgets.QTableWidget.SelectRows)
        self.layout.addWidget(self.table)
        self.table.cellDoubleClicked.connect(self.showDetail)
        self.load_data()
        
    def _create_card(self, title, value, color):
        container = QtWidgets.QFrame()
        container.setFixedSize(250, 160)
        container.setStyleSheet(f"""
            QFrame {{
                background-color: {color};
                border-radius: 20px;
                color: white;
                box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
            }}
        """)
        
        layout = QtWidgets.QVBoxLayout(container)
        layout.setContentsMargins(25, 20, 25, 20)

        title_label = QtWidgets.QLabel(title)
        title_label.setStyleSheet("font-size: 18px; font-weight: 600; color: rgba(255,255,255,0.9);")

        value_label = QtWidgets.QLabel(value)
        value_label.setStyleSheet("font-size: 56px; font-weight: bold; color: white;")
        
        layout.addStretch()
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        
        return container

    def load_data(self, search=None):
        try:
            if search:
                url = f'http://127.0.0.1:8000/api/search/{search}'
            else:
                url = 'http://127.0.0.1:8000/api/list/'
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.RequestException as e:
            QtWidgets.QMessageBox.warning(self, "Hata", f"Veri alınamadı: {e}")
            return

        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Ürün Adı", "Fiyat", "Resim", "Kategori", "Eklenme Tarihi", "Durum"])
        self.table.setRowCount(len(data))
        self.data = data
        for row, item in enumerate(data):
            self.table.setItem(row, 0, QtWidgets.QTableWidgetItem(str(item.get('id', ''))))
            self.table.setItem(row, 1, QtWidgets.QTableWidgetItem(item.get('isim', '')))
            self.table.setItem(row, 2, QtWidgets.QTableWidgetItem(str(item.get('fiyat', ''))))
            self.table.setItem(row, 3, QtWidgets.QTableWidgetItem(item.get('resim', '')))
            kategori = item.get('kategori', {}).get('kategoriName', '')
            self.table.setItem(row, 4, QtWidgets.QTableWidgetItem(kategori))
            self.table.setItem(row, 5, QtWidgets.QTableWidgetItem(item.get('tarih', '')))
            durum_text = "Mevcut" if item.get('durum', '') else "Stokta Yok"
            status_item = QtWidgets.QTableWidgetItem(durum_text)
            if durum_text == "Mevcut":
                status_item.setForeground(QtGui.QColor("#28a745"))
            else:
                status_item.setForeground(QtGui.QColor("#dc3545"))
            self.table.setItem(row, 6, status_item)

        self.table.resizeColumnsToContents()
        self.table.resizeRowsToContents()
        self.table.horizontalHeader().setStretchLastSection(True)

    def SearchGetData(self):
        deger = self.arama.text().strip()
        self.load_data(search=deger)

    def showDetail(self, row, column):
        from page.urun_guncelleme import urunGuncelleme
        id_item = self.table.item(row, 0)
        if id_item:
            id_value = id_item.text()
            self.deger = urunGuncelleme(id_value)
            self.deger.show()

    def eklemePage(self):
        self.ekle_pencere = urunEkleme()
        self.ekle_pencere.show()

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = SecondWindow()
    window.show()
    sys.exit(app.exec_())