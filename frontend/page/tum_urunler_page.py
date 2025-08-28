import sys
import requests
from PyQt5 import QtWidgets, QtCore, QtGui
from page.urun_ekleme_page import urunEkleme  

class SecondWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Menü Yönetim Paneli")
        self.setGeometry(200, 100, 1250, 750)
        self.setStyleSheet("background-color:#f5f6fa; font-family:Segoe UI;")

        self.layout = QtWidgets.QVBoxLayout(self)
        self.layout.setContentsMargins(30, 20, 30, 20)
        self.layout.setSpacing(25)

        # === Başlık 
        header_layout = QtWidgets.QHBoxLayout()
        header_label = QtWidgets.QLabel("Menü Dashboard")
        header_label.setStyleSheet("font-size:48px; font-weight:bold; color:#333; background-color:none;")
        header_layout.addWidget(header_label)
        header_layout.addStretch()


        # Menüye yeni ürün eklemek için kullanılır
        self.ekleme = QtWidgets.QPushButton("Ekle")
        self.ekleme.setFixedSize(140, 50)
        self.ekleme.setStyleSheet("""
            QPushButton {
                background-color: #38d9a9;
                color: white;
                font-size: 16px;
                font-weight: bold;
                border-radius: 15px;
                border: 2px solid #20c997;
            }
            QPushButton:hover {
                background-color: #20c997;
                border: 2px solid #38d9a9;
            }
            QPushButton:pressed {
                background-color: #12b886;
            }
        """)

        self.ekleme.clicked.connect(self.eklemePage)
        header_layout.addWidget(self.ekleme)
        self.layout.addLayout(header_layout)

        # === Kartlar (istatistikler) ===
        card_container = QtWidgets.QHBoxLayout()
        card_container.setSpacing(20)
        card_container.addWidget(self._create_card("Tüm Ürünler", "120", "#2e86de"))
        card_container.addWidget(self._create_card("En Fazla Alınan", "35", "#27ae60"))
        card_container.addWidget(self._create_card("Toplam Kategori", "12", "#f39c12"))
        card_container.addWidget(self._create_card("Aktif Ürünler", "90", "#8e44ad"))
        card_container.addWidget(self._create_card("Pasif Ürünler", "15", "#c0392b"))
        self.layout.addLayout(card_container)

        # Arama Barı
        search_container = QtWidgets.QHBoxLayout()
        self.arama = QtWidgets.QLineEdit()
        self.arama.setPlaceholderText("Ürün ara...")
        self.arama.setFixedHeight(45)
        self.arama.setStyleSheet("""
            QLineEdit {
                padding-left:15px;
                border:1px solid #ccc;
                border-radius:12px;
                font-size:14px;
                background:white;
            }
            QLineEdit:focus {
                border:2px solid #2e86de;
            }
        """)
        self.arama_btn = QtWidgets.QPushButton("Ara")
        self.arama_btn.setFixedSize(120, 45)
        self.arama_btn.setStyleSheet("""
            QPushButton {
                background-color:#2e86de;
                color:white;
                border:none;
                border-radius:12px;
                font-size:15px;
                font-weight:bold;
            }
            QPushButton:hover {
                background-color:#1e5fab;
            }
        """)
        self.arama_btn.clicked.connect(self.SearchGetData)
        search_container.addWidget(self.arama)
        search_container.addWidget(self.arama_btn)
        self.layout.addLayout(search_container)

        # === Tablo ===
        self.table = QtWidgets.QTableWidget()
        self.table.setStyleSheet("""
            QTableWidget {
                border: none;
                border-radius: 10px;
                background-color: #ffffff;
                gridline-color: #e0e0e0;
                font-size: 14px;
                font-family: Segoe UI;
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
        container.setFixedSize(240, 120)
        container.setStyleSheet(f"""
            QFrame {{
                border-radius:15px;
                background:white;
            }}
        """)
        shadow = QtWidgets.QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setOffset(0,4)
        container.setGraphicsEffect(shadow)

        layout = QtWidgets.QVBoxLayout(container)
        layout.setContentsMargins(15,15,15,15)

        titleLabel = QtWidgets.QLabel(title)
        titleLabel.setStyleSheet("font-size:14px; font-weight:600; color:#555;")
        valueLabel = QtWidgets.QLabel(value)
        valueLabel.setStyleSheet(f"font-size:28px; font-weight:bold; color:{color};")
        valueLabel.setAlignment(QtCore.Qt.AlignCenter)

        layout.addWidget(titleLabel)
        layout.addStretch()
        layout.addWidget(valueLabel)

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
        self.table.setHorizontalHeaderLabels(["ID","Ürün İsmi","Fiyat","Resim","Kategori","Tarih","Durum"])
        self.table.setRowCount(len(data))
        self.data = data
        for row, item in enumerate(data):
            self.table.setItem(row,0,QtWidgets.QTableWidgetItem(str(item.get('id',''))))
            self.table.setItem(row,1,QtWidgets.QTableWidgetItem(item.get('isim','')))
            self.table.setItem(row,2,QtWidgets.QTableWidgetItem(str(item.get('fiyat',''))))
            self.table.setItem(row,3,QtWidgets.QTableWidgetItem(item.get('resim','')))
            kategori = item.get('kategori',{}).get('kategoriName','')
            self.table.setItem(row,4,QtWidgets.QTableWidgetItem(kategori))
            self.table.setItem(row,5,QtWidgets.QTableWidgetItem(item.get('tarih','')))
            durum = 'Aktif' if item.get('durum','') else 'Pasif'
            self.table.setItem(row,6,QtWidgets.QTableWidgetItem(durum))

        self.table.resizeColumnsToContents()
        self.table.resizeRowsToContents()
        self.table.horizontalHeader().setStretchLastSection(True)

    def SearchGetData(self):
        deger = self.arama.text().strip()
        self.load_data(search=deger)

    def showDetail(self, row, column):
        from page.urun_guncelleme import urunGuncelleme
        id_item = self.table.item(row,0)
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
