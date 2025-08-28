import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests

class MasaSecme(QtWidgets.QWidget):
    PENCERE_ISMI = 'Sipariş Dashboard'
    PENCERE_BOYUT = (100, 100, 1200, 800)
    MASA_LIST = 'http://127.0.0.1:8000/api/siparis-olusturma/masa-list/'

    def __init__(self, item=None):
        super().__init__()
        self.setWindowTitle(MasaSecme.PENCERE_ISMI)
        self.setGeometry(*MasaSecme.PENCERE_BOYUT)
        self.setStyleSheet("background-color: #F0F4F7;")
        self.setup_ui()

    def setup_ui(self):
        self.main_layout = QtWidgets.QVBoxLayout(self)
        self.main_layout.setContentsMargins(40, 40, 40, 40)
        self.main_layout.setSpacing(25)

        # Dashboard başlığı ve istatistikler için yatay bir layout
        header_stats_layout = QtWidgets.QHBoxLayout()

        # Dashboard başlığı
        dashboard_title_layout = QtWidgets.QVBoxLayout()
        title_label = QtWidgets.QLabel('Sipariş Dashboard')
        title_label.setStyleSheet("font-size: 38px; font-weight: bold; color: black; background-color:none;")
        dashboard_title_layout.addWidget(title_label)

        # İstatistikler (Boş/Dolu Masa)
        stats_layout = QtWidgets.QHBoxLayout()
        stats_layout.setSpacing(20)
        masa_sayilari = self.Masa_info()
        self.masaSayilari(stats_layout, 'Boş Masa', masa_sayilari['pasif'], '#2ECC71')
        self.masaSayilari(stats_layout, 'Dolu Masa', masa_sayilari['aktif'], '#E74C3C')
        
        dashboard_title_layout.addLayout(stats_layout)
        header_stats_layout.addLayout(dashboard_title_layout)
        header_stats_layout.addStretch(1) # Sağda boşluk bırak

        self.main_layout.addLayout(header_stats_layout)

        # Masalar başlığı
        masalar_label = QtWidgets.QLabel('Masalar')
        masalar_label.setStyleSheet("font-size: 38px; font-weight: bold; color: black; background-color:none;")
        self.main_layout.addWidget(masalar_label)

        # Masa Kartları (Grid Layout)
        self.masa_grid_layout = QtWidgets.QGridLayout()
        self.masa_grid_layout.setSpacing(25)
        self.main_layout.addLayout(self.masa_grid_layout)

        self.masaDesigin()
        self.main_layout.addStretch(1)

    def ApiGetResponse(self, url):
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API'den veri alınırken hata oluştu: {e}")
            return []

    def masaSayilari(self, parent_layout, label_title, value, color):
        stats_container = QtWidgets.QWidget()
        stats_container.setFixedSize(200, 100)
        stats_container.setStyleSheet(f"""
            QWidget {{
                background-color: white;
                border-radius: 12px;
            }}
            QLabel {{
                color: black;
            }}
        """)

        # Gölge Efekti
        shadow_effect = QtWidgets.QGraphicsDropShadowEffect()
        shadow_effect.setBlurRadius(20)
        shadow_effect.setOffset(0, 5)
        shadow_effect.setColor(QtGui.QColor(0, 0, 0, 40))
        stats_container.setGraphicsEffect(shadow_effect)

        layout = QtWidgets.QHBoxLayout(stats_container)
        layout.setContentsMargins(0, 0, 0, 0)

        # Renkli şerit
        color_strip = QtWidgets.QWidget()
        color_strip.setFixedSize(30, 100)
        color_strip.setStyleSheet(f"background-color: {color}; border-top-left-radius: 12px; border-bottom-left-radius: 12px;")
        layout.addWidget(color_strip)

        # Metinler
        text_layout = QtWidgets.QVBoxLayout()
        text_layout.setSpacing(5)

        value_label = QtWidgets.QLabel(f'{value}')
        value_label.setStyleSheet("font-size: 38px; font-weight: bold; color: black;")

        title_label = QtWidgets.QLabel(label_title)
        title_label.setStyleSheet("font-size: 14px; font-weight: normal; color: black;")

        text_layout.addWidget(value_label, alignment=QtCore.Qt.AlignCenter)
        text_layout.addWidget(title_label, alignment=QtCore.Qt.AlignCenter)

        layout.addLayout(text_layout)
        parent_layout.addWidget(stats_container)

    def masaDesigin(self):
        masalar = self.ApiGetResponse(self.MASA_LIST)
        row, col = 0, 0
        for masa in masalar:
            masa_widget = QtWidgets.QWidget()
            masa_widget.setFixedSize(200, 100)

            if masa.get("durum") == 1:
                border_color = "#E74C3C"
            else:
                border_color = "#2ECC71"

            masa_widget.setStyleSheet(f"""
                QWidget {{
                    background-color: white;
                    border-radius: 12px;
                }}
            """)

            shadow_effect = QtWidgets.QGraphicsDropShadowEffect()
            shadow_effect.setBlurRadius(20)
            shadow_effect.setOffset(0, 5)
            shadow_effect.setColor(QtGui.QColor(0, 0, 0, 40))
            masa_widget.setGraphicsEffect(shadow_effect)

            vbox = QtWidgets.QVBoxLayout(masa_widget)
            vbox.setContentsMargins(15, 10, 15, 10)

            # Masa No ve durum şeridi
            top_layout = QtWidgets.QHBoxLayout()
            masa_label = QtWidgets.QLabel(f"{masa['masaNumarası']}")
            masa_label.setStyleSheet("font-size: 32px; font-weight: bold; color: black;")
            top_layout.addWidget(masa_label)
            top_layout.addStretch(1)

            status_strip = QtWidgets.QWidget()
            status_strip.setFixedSize(15, 15)
            status_strip.setStyleSheet(f"background-color: {border_color}; border-radius: 7px;")
            top_layout.addWidget(status_strip)

            vbox.addLayout(top_layout)

            # Fiyat ve Sipariş Sayısı
            bottom_layout = QtWidgets.QHBoxLayout()

            toplam_fiyat = masa.get("toplamFiyat", 0.0)
            fiyat_label = QtWidgets.QLabel(f"{toplam_fiyat:,.2f}₺")
            fiyat_label.setStyleSheet("font-size: 18px; font-weight: bold; color: black;")

            adet_label = QtWidgets.QLabel(f"6 Adet\nSipariş")
            adet_label.setStyleSheet("font-size: 14px; color: #555;")

            bottom_layout.addWidget(fiyat_label)
            bottom_layout.addStretch(1)
            bottom_layout.addWidget(adet_label)

            vbox.addLayout(bottom_layout)

            self.masa_grid_layout.addWidget(masa_widget, row, col)

            col += 1
            if col == 6:
                col = 0
                row += 1

    def Masa_info(self):
        aktif = 0
        pasif = 0
        for item in self.ApiGetResponse(self.MASA_LIST):
            if item.get('durum'):
                aktif += 1
            else:
                pasif += 1
        return {'aktif': aktif, 'pasif': pasif}

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MasaSecme()
    window.show()
    sys.exit(app.exec_())