import sys
from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtCore import QSize, Qt
from PyQt5.QtGui import QIcon
from main import Ui_MainWindow

from page._menu.tum_urunler_page import SecondWindow
from page._menu.urun_ekleme_page import urunEkleme
from page._alinan_urunler.alinan_urun_dashboard import AlinanUrunlerDashboard
from page._siparis.masaya_urun_ekleme_page import MasaSiparis
from page._onceki_siparisler.onceki_siparisler_page import OncekiSiparisler
from page._menu_stok.menu_stok_page import MenuStokMain
from page._faturalar.fatura_giris_page import FaturaGirisWindow
# from page._faturalar.tum_faturalar_sayfasi import Faturalar
from page._faturalar.tum_faturalar_contact import Faturalar

from page._masalar.masa_home import MasaHome
from page.raporlar_page import SecondWindow as RaporlarPage
from page._alinan_urunler.alinan_yer_ekleme import AlinanYerEkle
# from page._alinan_urunler.alinan_urun_ekleme_page import AlinanUrunler as alinanurunEkle
from page._tedarikciler.tedarikci_dashboard import TedarikciDesigin
from page._menu_kategori.data_manager import MenuKategoriHome
from page._alinan_urunler.alinan_urun_ekle_contact import AlinanUrunEkle

from page._kullanici_olustur.kullanici_olustur_con import KullaniciOlustur

class AccordionButton(QtWidgets.QPushButton):
    """Akordiyon üst menü butonu"""
    def __init__(self, text, icon_path=None, parent=None):
        super().__init__(text, parent)
        self.setCheckable(True)
        self.setStyleSheet("""
            QPushButton {
                background-color: #000000;
                color: #E0E0E0;
                border: none;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
                padding: 12px 15px;
                text-align: left;
                margin-top: 5px;
            }
            QPushButton:hover {
                background-color: #222222;
            }
            QPushButton:checked {
                background-color: #282828;
                border-left: 4px solid #FFD700;
                padding-left: 11px;
            }
        """)

class SubMenuButton(QtWidgets.QPushButton):
    """Alt menü butonu"""
    def __init__(self, text, callback, parent=None):
        super().__init__(text, parent)
        self.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #B0B0B0;
                border: none;
                border-radius: 5px;
                font-size: 13px;
                padding: 8px 15px;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #222222;
                color: #FFFFFF;
            }
        """)
        self.clicked.connect(callback)

class MyApp(QtWidgets.QMainWindow):
    def __init__(self, user=None):
        super().__init__()
        self.user = user
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.initUI()
        self.showMaximized()
        self.dock_container = self.dockWidgetOlusturma()
        self.create_menu()

    def initUI(self):
        self.setWindowTitle(f"Cafe Yönetim - Hoşgeldin {self.user['username']}" if self.user else "Cafe Yönetim")
        
    def dockWidgetOlusturma(self):
        self.dock = QtWidgets.QDockWidget("Menü", self)
        self.addDockWidget(QtCore.Qt.LeftDockWidgetArea, self.dock)
        
        # Ana menü container'ı için stil
        dock_container = QtWidgets.QWidget()
        self.dock.setWidget(dock_container)
        self.dock.setMinimumWidth(250)
        self.dock.setMaximumWidth(300)
        
        self.dock.setStyleSheet("""
            QDockWidget { 
                border: none;
            }
            QDockWidget::title {
                background-color: #121212;
                color: #E0E0E0;
                border-top-left-radius: 10px;
                border-top-right-radius: 10px;
                padding: 10px;
                text-align: center;
                font-size: 16px;
                font-weight: bold;
            }
            QDockWidget > QWidget { 
                background-color: #0b0d10;
            }
        """)
        return dock_container

    def create_menu(self):
        en=0
        import os, json
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))# Dosyanın bulunduğu kısım önemli
        print(BASE_DIR)
        if en==0:
            json_path = os.path.join(BASE_DIR, 'langue', 'en.json')
        else:
            json_path = os.path.join(BASE_DIR, 'langue', 'tr.json')


        

        layout = QtWidgets.QVBoxLayout(self.dock_container)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)
        with open(json_path, 'r', encoding='utf-8') as dosya:
            oku = json.load(dosya)
            # Kullanıcı Adı Başlığı
            user_name_label = QtWidgets.QLabel(f"{oku['user']['welcome']},{self.user['username']}", self.dock_container)
            user_name_label.setStyleSheet("color: #FFD700; font-size: 18px; font-weight: bold; text-align: center;")
            layout.addWidget(user_name_label, alignment=QtCore.Qt.AlignCenter)
            
            # Kullanıcı Yetkisi
            user_role_label = QtWidgets.QLabel(f"{oku['user']['authority']} {self.user['role']}", self.dock_container)
            user_role_label.setStyleSheet("color: #B0B0B0; font-size: 12px; font-weight: normal; margin-bottom: 20px; text-align: center;")
            layout.addWidget(user_role_label, alignment=QtCore.Qt.AlignCenter)
            
        # Menü verisi (akordiyon menü)

            menu_data = {
                f"{oku['menu']['product_inventory']}": [
                    (oku['submenu']['all_products'], self.tumUrunlerSayfasiniAc),
                    # (oku['submenu']['menu_stock'], self.stokSayfasiniAc),
                    ("Menu Stock New",self.stokSayisiYeniTasarim),
                    (oku['submenu']['add_new_product'], self.urun_ekle),
                    (oku['submenu']['add_category'], self.menu_kategori),
                ],
                f"{oku['menu']['purchased_products']}": [
                    (oku['submenu']['purchased_products'], self.alinanUrunDashboardSayfasiniAc),
                    (oku['submenu']['add_purchased_product'],self.alinan_urun_ekle),
                    (oku['submenu']['add_supplier'],self.tedarikciler_desigin),

                ],
                f"{oku['menu']['order_management']}": [
                    (oku['submenu']['add_product_to_table'], self.siparisSayfasiniAc),
                    (oku['submenu']['previous_orders'], self.oncekiSiparislerSayfasiniAc)
                ],
                f"{oku['menu']['invoices']}": [
                    (oku['submenu']['invoice_entry'], self.fatura_giris),
                    (oku['submenu']['all_invoices'], self.tum_faturalar)
                ],
                f"{oku['menu']['table_management']}": [
                    (oku['submenu']['create_table'], self.masa_olustur)
                ],
                f"{oku['menu']['reporting']}": [
                    (oku['submenu']['reports'], self.raporlarSayfasiniAc)
                ],
            }

        if self.user.get("role") in ['Yönetici',"admin"]:
            # yukardaki listeden bunu silmemzin ayrı bir şekilde yapmamız gerekiyor, bu şekilde kullanıcı girdi vs yapılabiliyor
            menu_data["👤User Management"] = [
                ('Create a New User', self.yeni_kullanici_olustur_def),
                ('Tüm Kullanıcılar', self.kullanici_yonetim_paneli)

            ]



        # Menü butonlarını oluştur
        for menu_name, submenus in menu_data.items():
            top_button = AccordionButton(menu_name)
            layout.addWidget(top_button)

            # Alt menü container'ı
            sub_container = QtWidgets.QWidget()
            sub_layout = QtWidgets.QVBoxLayout(sub_container)
            sub_layout.setContentsMargins(15, 0, 0, 0)
            sub_layout.setSpacing(2)

            for sub_name, callback in submenus:
                sub_btn = SubMenuButton(sub_name, callback)
                sub_layout.addWidget(sub_btn)

            sub_container.setVisible(False)
            layout.addWidget(sub_container)

            # Akordiyon aç/kapa
            def toggle_submenu(checked, container=sub_container):
                container.setVisible(checked)
            top_button.toggled.connect(toggle_submenu)
            
        layout.addStretch()
        version_label = QtWidgets.QLabel("v1.2.0", self.dock_container)
        version_label.setStyleSheet("color: #888888; font-size: 12px; margin-top: 10px;")
        layout.addWidget(version_label, alignment=QtCore.Qt.AlignCenter)

    # --- Sayfa açma fonksiyonları ---
    def tumUrunlerSayfasiniAc(self):
        self.setCentralWidget(SecondWindow())

    def alinanUrunDashboardSayfasiniAc(self):
        self.setCentralWidget(AlinanUrunlerDashboard())

    def siparisSayfasiniAc(self):
        self.setCentralWidget(MasaSiparis())

    def oncekiSiparislerSayfasiniAc(self):
        self.setCentralWidget(OncekiSiparisler())

    def stokSayfasiniAc(self):
        self.setCentralWidget(MenuStokMain())

    def fatura_giris(self):
        self.setCentralWidget(FaturaGirisWindow())

    def tum_faturalar(self):
        self.setCentralWidget(Faturalar())

    def masa_olustur(self):
        self.setCentralWidget(MasaHome())

    def raporlarSayfasiniAc(self):
        self.setCentralWidget(RaporlarPage())

    def urun_ekle(self):
        self.deger=urunEkleme()
        self.deger.show()


    def tefarikci_ekle(self):
        self.value=AlinanYerEkle()
        self.value.show() 

    def tedarikciler_desigin(self):
        self.setCentralWidget(TedarikciDesigin())

        # self.value=TedarikciDesigin()
        # self.value.show()

    def menu_kategori(self):
        self.setCentralWidget(MenuKategoriHome())

    def alinan_urun_ekle(self):
        self.value=AlinanUrunEkle()
        self.value.show()

    def stokSayisiYeniTasarim(self):
        from page._menu_stok._menu_stok import MenuStokHomePage
        self.setCentralWidget(MenuStokHomePage())


    def yeni_kullanici_olustur_def(self):
        self.setCentralWidget(KullaniciOlustur())

        # Sayfa widget olarak açılmak istersem bu kodu kullanmamız gerekiyor
        # self.value=KullaniciOlustur()
        # self.value.show()

    def kullanici_yonetim_paneli(self):
        import keyring
        try:
            from .page._tum_kullanicilar.tum_kullanicilar import AdminUserList
        except:
            from page._tum_kullanicilar.tum_kullanicilar import AdminUserList
        token = keyring.get_password("CafeYonetimApp", "access_token")
        self.setCentralWidget(AdminUserList(token=token))
        


def app():
    app = QtWidgets.QApplication(sys.argv)
    win = MyApp(user={"username":"Erkut", "role": "Yönetici"})
    win.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    app()
