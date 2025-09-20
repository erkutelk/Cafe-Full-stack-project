import sys
import requests
from PyQt5 import QtWidgets, QtCore, QtGui

# Assuming these modules are available
from page._menu.urun_ekleme_page import urunEkleme
from page._menu.urun_guncelleme import urunGuncelleme

class SecondWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        try:
            menu = requests.get('http://127.0.0.1:8000/api/menu-dashboard/').json()
        except requests.exceptions.RequestException as e:
            QtWidgets.QMessageBox.warning(self, "Hata", f"Menü verileri alınamadı: {e}")
            menu = {'pasif-urun': 0, 'aktif-urun': 0, 'toplam-kategori': 0, 'toplam-urun': 0}

        self.setWindowTitle("Café Ops - Menü Yönetimi")
        self.setGeometry(200, 100, 1600, 950)
        self.setStyleSheet("""
            QWidget {
                background-color: #f8f9fa; /* Lighter background */
                font-family: 'Inter', 'Segoe UI', sans-serif;
                color: #212529; /* Darker text */
            }
        """)

        self.layout = QtWidgets.QVBoxLayout(self)
        self.layout.setContentsMargins(50, 40, 50, 40)
        self.layout.setSpacing(30)

        # --- Header Section (Title & Button) ---
        header_layout = QtWidgets.QHBoxLayout()
        header_layout.setSpacing(20)

        header_label = QtWidgets.QLabel("Menü Yönetimi")
        header_label.setStyleSheet("font-size: 48px; font-weight: 700; color: #1a237e; background-color:none;")
        header_layout.addWidget(header_label)
        header_layout.addStretch()

        self.ekleme = QtWidgets.QPushButton("Yeni Ürün Ekle")
        self.ekleme.setFixedSize(220, 50)
        self.ekleme.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50; /* Green */
                color: white;
                font-size: 16px;
                font-weight: 600;
                border: none;
                border-radius: 25px;
                padding: 10px 20px;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3e8e41;
            }
        """)
        self.ekleme.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.ekleme.clicked.connect(self.eklemePage)
        header_layout.addWidget(self.ekleme)
        self.layout.addLayout(header_layout)
        
        # --- Spacer Line ---
        spacer_line = QtWidgets.QFrame()
        spacer_line.setFrameShape(QtWidgets.QFrame.HLine)
        spacer_line.setFrameShadow(QtWidgets.QFrame.Sunken)
        spacer_line.setStyleSheet("color: #e9ecef;")
        self.layout.addWidget(spacer_line)

        # --- Statistics Cards ---
        card_container = QtWidgets.QHBoxLayout()
        card_container.setSpacing(20)
        card_container.addWidget(self._create_card("Toplam Ürünler", str(menu['toplam-urun']), "#2196F3")) # Blue
        card_container.addWidget(self._create_card("Aktif Ürünler", str(menu['aktif-urun']), "#4CAF50")) # Green
        card_container.addWidget(self._create_card("Pasif Ürünler", str(menu['pasif-urun']), "#F44336")) # Red
        card_container.addWidget(self._create_card("Kategori Sayısı", str(menu['toplam-kategori']), "#FF9800")) # Orange
        self.layout.addLayout(card_container)

        # --- Search & Filter Section ---
        search_filter_container = QtWidgets.QHBoxLayout()
        search_filter_container.setSpacing(15)
        
        self.arama = QtWidgets.QLineEdit()
        self.arama.setPlaceholderText("Ürün adına, kategoriye veya ID'ye göre ara...")
        self.arama.setFixedHeight(45)
        self.arama.setStyleSheet("""
            QLineEdit {
                padding: 0 15px;
                border: 1px solid #ced4da;
                border-radius: 22px;
                font-size: 15px;
                background: white;
            }
            QLineEdit:focus {
                border: 2px solid #5cb85c;
                box-shadow: 0 0 8px rgba(92, 184, 92, 0.3);
            }
        """)
        self.arama.returnPressed.connect(self.SearchGetData)
        
        self.clear_btn = QtWidgets.QPushButton("Temizle")
        self.clear_btn.setFixedSize(100, 45)
        self.clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                border: none;
                border-radius: 22px;
                font-size: 15px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        self.clear_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.clear_btn.clicked.connect(self.clearSearch)
        
        search_filter_container.addWidget(self.arama)
        search_filter_container.addWidget(self.clear_btn)
        self.layout.addLayout(search_filter_container)

        # --- Data Table Container ---
        self.table_frame = QtWidgets.QFrame()
        self.table_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
            }
        """)
        self.table_frame_layout = QtWidgets.QVBoxLayout(self.table_frame)
        self.table_frame_layout.setContentsMargins(15, 15, 15, 15)

        self.table = QtWidgets.QTableWidget()
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: transparent;
                border: none;
                gridline-color: #e9ecef;
                font-size: 14px;
                selection-background-color: #e0f7fa; /* Light blue */
                selection-color: #00796b; /* Dark cyan */
            }
            QHeaderView::section {
                background-color: #f1f3f5;
                padding: 15px;
                font-weight: 600;
                font-size: 15px;
                border: none;
                border-bottom: 1px solid #dee2e6;
            }
            QTableWidget::item {
                padding: 10px;
            }
        """)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QtWidgets.QTableWidget.SelectRows)
        self.table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        
        self.table.cellDoubleClicked.connect(self.showDetail)
        self.table_frame_layout.addWidget(self.table)
        self.layout.addWidget(self.table_frame)
        self.load_data()
        
    def _create_card(self, title, value, color):
        """Creates a modern-looking statistic card with a solid color."""
        container = QtWidgets.QFrame()
        container.setFixedSize(270, 140)
        container.setStyleSheet(f"""
            QFrame {{
                background-color: {color};
                border-radius: 18px;
                color: white;
                box-shadow: 0 6px 18px rgba(0, 0, 0, 0.1);
            }}
        """)
        
        layout = QtWidgets.QVBoxLayout(container)
        layout.setContentsMargins(25, 20, 25, 20)
        
        title_label = QtWidgets.QLabel(title)
        title_label.setStyleSheet("font-size: 16px; font-weight: 500; color: rgba(255,255,255,0.9);")
        
        value_label = QtWidgets.QLabel(value)
        value_label.setStyleSheet("font-size: 48px; font-weight: bold; color: white;")
        
        layout.addWidget(title_label)
        layout.addStretch()
        layout.addWidget(value_label)
        
        return container

    def load_data(self, search=None):
        servis=MenuServis()
        data=servis.tum_urunler(search)

        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Ürün Adı", "Fiyat", "Resim", "Kategori", "Eklenme Tarihi", "Durum"])
        self.table.setRowCount(len(data))
        self.data = data
        
        for row, item in enumerate(data):
            self.table.setItem(row, 0, QtWidgets.QTableWidgetItem(str(item.get('id', ''))))
            self.table.setItem(row, 1, QtWidgets.QTableWidgetItem(item.get('isim', '')))
            self.table.setItem(row, 2, QtWidgets.QTableWidgetItem(str(item.get('fiyat', '')) + " ₺"))
            self.table.setItem(row, 3, QtWidgets.QTableWidgetItem(item.get('resim', '')))
            kategori = item.get('kategori', {}).get('kategoriName', '')
            self.table.setItem(row, 4, QtWidgets.QTableWidgetItem(kategori))
            self.table.setItem(row, 5, QtWidgets.QTableWidgetItem(item.get('tarih', '')[:10]))
            
            durum_text = "Aktif" if item.get('durum', '') else "Pasif"
            status_item = QtWidgets.QTableWidgetItem(durum_text)
            status_item.setTextAlignment(QtCore.Qt.AlignCenter)
            if item.get('durum'):
                status_item.setForeground(QtGui.QColor("#28a745"))
            else:
                status_item.setForeground(QtGui.QColor("#dc3545"))
            self.table.setItem(row, 6, status_item)

        self.table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.table.resizeColumnsToContents()

    def SearchGetData(self):
        deger = self.arama.text().strip()
        self.load_data(search=deger)

    def clearSearch(self):
        self.arama.clear()
        self.load_data()

    def showDetail(self, row, column):
        id_item = self.table.item(row, 0)
        if id_item:
            id_value = id_item.text()
            self.deger = urunGuncelleme(id_value)
            self.deger.show()

    def eklemePage(self):
        self.ekle_pencere = urunEkleme()
        self.ekle_pencere.show()

class MenuServis:
    def tum_urunler(self,search=None):
        try:
            if search:
                url = f'http://127.0.0.1:8000/api/search/{search}'
            else:
                url = 'http://127.0.0.1:8000/api/list/'
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            return data
        except requests.exceptions.RequestException as e:
            QtWidgets.QMessageBox.warning(self, "Hata", f"Veri alınamadı: {e}")
            return

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = SecondWindow()
    window.show()
    sys.exit(app.exec_())