import sys
import requests
from PyQt5 import QtWidgets, QtCore

try:
    from menu_stok_ds import Ui_MainWindow
except ImportError:
    from .menu_stok_ds import Ui_MainWindow


class MenuStokHomePage(QtWidgets.QMainWindow):
    """Ana stok yönetim sayfası"""
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.servis = MenuStokServis()
        self.ui.tabWidget.setCurrentIndex(0) # tabwidget ilk bu sayfa açılsın
        # Bileşenler
        self.tablo = self.ui.tableWidget
        self.tablo_besten_dusuk = self.ui.tableWidget_2
        self.stok_biten_urunler_tablo = self.ui.tableWidget_3

        # Tablo verilerini yükle
        self._table_load(self.tablo, self.servis.get)
        self._table_load(self.tablo_besten_dusuk, self.servis.stok_besten_dusuk)
        self._table_load(self.stok_biten_urunler_tablo, self.servis.stok_biten_urunler)

        # Çift tıklama olayı
        self.tablo.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.tablo_besten_dusuk.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.stok_biten_urunler_tablo.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.export = Export_islemleri()
        self.ui.pushButton.clicked.connect(self.export.excell_disari_aktar)
        self.ui.pushButton_2.clicked.connect(self.export.xml_disari_aktar)

    def _table_load(self, tablo, servis_func):
        veri_listesi = servis_func()
        tablo.setColumnCount(5)
        tablo.setHorizontalHeaderLabels(['ID', 'Product Name', 'Price', 'Stock', 'Warning Stock'])
        tablo.horizontalHeader().setStretchLastSection(True)
        tablo.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        tablo.setRowCount(len(veri_listesi))
        for satir_index, veri in enumerate(veri_listesi):
            tablo.setItem(satir_index, 0, QtWidgets.QTableWidgetItem(str(veri.get('id', ''))))
            tablo.setItem(satir_index, 1, QtWidgets.QTableWidgetItem(veri.get('Menu_Urun_ID', {}).get('isim', '')))
            tablo.setItem(satir_index, 2, QtWidgets.QTableWidgetItem(str(veri.get('Menu_Urun_ID', {}).get('fiyat', ''))))
            tablo.setItem(satir_index, 3, QtWidgets.QTableWidgetItem(str(veri.get('Stok', ''))))
            tablo.setItem(satir_index, 4, QtWidgets.QTableWidgetItem(str(veri.get('Uyari_Stok', ''))))

            # ID'yi UserRole olarak gizli tut
            tablo.item(satir_index, 0).setData(QtCore.Qt.UserRole, veri.get('id', None))

        tablo.setStyleSheet("""
            QHeaderView::section { font-size: 7pt; }
            QTableWidget { font-size: 7pt; }
        """)

    def on_item_double_clicked(self, item):
        """Çift tıklanan ürünün detay sayfasını açar"""
        row = item.row()
        urun_item = self.tablo.item(row, 0)
        urun_id = urun_item.data(QtCore.Qt.UserRole)

        try:
            from page._menu_stok.stok_guncelle_page import Stok_Guncelle
            self.deger = Stok_Guncelle(urun_id)
            self.deger.show()
            print("Seçilen ürün ID:", urun_id)
        except ModuleNotFoundError:
            print("Stok_Guncelle modülü bulunamadı. Ürün ID:", urun_id)
        except Exception as e:
            print(f"Ürün detay sayfası açılırken hata: {e}")


class MenuStokServis:
    """API’den stok verilerini çeker"""
    BASE_URL = 'http://127.0.0.1:8000'

    def json_get(self, url):
        """API’den güvenli şekilde JSON alır, hata varsa boş liste döner"""
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            try:
                return response.json()
            except requests.exceptions.JSONDecodeError:
                print(f"JSON decode hatası. Response text: {response.text}")
                return []
        except requests.exceptions.RequestException as e:
            print(f"API hatası: {e}")
            return []

    def get(self):
        """Tüm stok bilgisi"""
        return self.json_get(f'{self.BASE_URL}/stok/')

    def stok_besten_dusuk(self):
        """Stok bilgileri 5’ten düşük olan ürünler"""
        return self.json_get(f'{self.BASE_URL}/stok-besten-dusuk/')

    def stok_biten_urunler(self):
        """Stokları biten ürünler"""
        return self.json_get(f'{self.BASE_URL}/stok-biten-urunler/')


class Export_islemleri:
    def __init__(self):
        self.servis = MenuStokServis()

    def excell_disari_aktar(self):
        import pandas as pd
        import os


        json_response = self.servis.get()

        df = pd.json_normalize(#Verileri düzgün bir excel fortamtında aktarmak için kullanılır
            json_response,
            sep='_'
        )

        df = df[[
            'id',
            'Menu_Urun_ID_isim',
            'Menu_Urun_ID_fiyat',
            'Stok',
            'Uyari_Stok',
            'Son_Guncelleme',
            'Menu_Urun_ID_kategori_kategoriName'
        ]]
        df.columns = ['ID', 'Ürün Adı', 'Fiyat', 'Stok', 'Uyarı Stok', 'Son Güncelleme', 'Kategori']


        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")#Dosya direkt masaüstüne kaydetsin dedik
        file_path = os.path.join(desktop_path, 'Stok_bilgileri_tamami.xlsx')
        df.to_excel(file_path, index=False)

        df.to_excel('Stok_bilgileri_tamami.xlsx', index=False)

    def xml_disari_aktar(self):
        import pandas as pd
        import os

        json_response = self.servis.get()

        df = pd.json_normalize(
            json_response,
            sep='_'
        )

        df = df[[
            'id',
            'Menu_Urun_ID_isim',
            'Menu_Urun_ID_fiyat',
            'Stok',
            'Uyari_Stok',
            'Son_Guncelleme',
            'Menu_Urun_ID_kategori_kategoriName'
        ]]
        df.columns = ['ID', 'Urun_Adi', 'Fiyat', 'Stok', 'Uyari_Stok', 'Son_Guncelleme', 'Kategori']

        # Masaüstü yolu
        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        file_path = os.path.join(desktop_path, 'Stok_bilgileri_tamami.xml')

        # XML olarak kaydet
        df.to_xml(file_path, index=False, root_name='Stoklar', row_name='Urun')
        print(f"XML dosyası masaüstüne kaydedildi: {file_path}")






        
        

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuStokHomePage()
    window.show()
    sys.exit(app.exec_())
