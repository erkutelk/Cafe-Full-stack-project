import sys
from PyQt5 import QtWidgets, QtCore, QtGui
from main import Ui_MainWindow
from page._menu.tum_urunler_page import SecondWindow
from page._menu.urun_ekleme_page import urunEkleme
from page._alinan_urunler.alinan_urun_ekleme_page import AlinanUrunler
from page._alinan_urunler.alinan_urun_dashboard import AlinanUrunlerDashboard
from page._siparis.masaya_urun_ekleme_page import MasaSiparis
from page._onceki_siparisler.onceki_siparisler_page import OncekiSiparisler
from page._menu_stok.menu_stok_page import MenuStokMain

from page._faturalar.fatura_giris_page import FaturaGiris
from page._faturalar.tum_faturalar_sayfasi import Faturalar

from page._masalar.masa_home import MasaHome


class MyApp(QtWidgets.QMainWindow):
    def __init__(self,user=None):
        super().__init__()
        self.user=user
            
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.initUI()

        self.showMaximized()
        self.dock_container = self.dockWidgetOlusturma()
        self.create_menu_buttons()

    def initUI(self):
        self.setWindowTitle(f"Cafe Yönetim - Hoşgeldin {self.user['username']}" if self.user else "Cafe Yönetim")
    def create_menu_buttons(self):
        layout = QtWidgets.QVBoxLayout(self.dock_container)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(12)
        try:
            app_name_label = QtWidgets.QLabel(f"Cafe Yönetim {self.user['username']}{self.user['role']}", self.dock_container)
        except:
            app_name_label = QtWidgets.QLabel(f"Cafe Yönetim Admin Yönetim", self.dock_container)
        # Buradki blok programı buradan çalıştırdığımda hata vermesin diye ekledim o yüzden burası silinebilir
        app_name_label.setAlignment(QtCore.Qt.AlignLeft)
        app_name_label.setStyleSheet("""
            QLabel {
                color: #FFFFFF;
                font-size: 20px;
                font-weight: bold;
                padding-left: 5px;
            }
        """)
        layout.addWidget(app_name_label)
        version_label = QtWidgets.QLabel("v1.0.0", self.dock_container)
        version_label.setAlignment(QtCore.Qt.AlignLeft)
        version_label.setStyleSheet("""
            QLabel {
                color: #8D99AE;
                font-size: 11px;
                padding-left: 5px;
                padding-bottom: 25px;
            }
        """)
        layout.addWidget(version_label)
        buttons_data = [
            ("Tüm Ürünler", self.tumUrunlerSayfasiniAc),
            # ("Alınan Ürün Ekle", self.alinanUrunlerSayfasiniAc),
            ("Dashboard", self.alinanUrunDashboardSayfasiniAc),
            ("Siparişler", self.siparisSayfasiniAc),
            ("Geçmiş Siparişler", self.oncekiSiparislerSayfasiniAc),
            ("Menü Stok", self.stokSayfasiniAc),
            ("Raporlar",self.RaporlarPage),
            ("Fatura Gir",self.fatura_giris),
            ("Tüm Faturalar",self.tum_faturalar),
            ("Masa Oluştur",self.masa_olustur)
        ]
        for text, callback in buttons_data:
            button = self._create_button(text, self.dock_container, callback)
            layout.addWidget(button)
        layout.addStretch()

    def _create_button(self, text, parent, callback):
        button = QtWidgets.QPushButton(text, parent)
        button.setMinimumHeight(50)
        button.setStyleSheet("""
            QPushButton {
                background-color: #2D3250;
                color: #ECF0F1;
                border: none;
                border-left: 5px solid transparent;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
                padding: 10px;
                text-align: left;
                padding-left: 20px;
                box-shadow: 0px 4px 15px rgba(0, 0, 0, 0.3);
                transition: all 0.3s ease;
            }
            QPushButton:hover {
                background-color: #3C4263;
                border-left: 5px solid #64D3EB;
                box-shadow: 0px 6px 20px rgba(0, 0, 0, 0.5);
                transform: translateY(-2px);
            }
            QPushButton:pressed {
                background-color: #21253A;
                border-left: 5px solid #48A3C3;
                box-shadow: 0px 2px 10px rgba(0, 0, 0, 0.3);
                transform: translateY(1px);
            }
        """)
        button.clicked.connect(callback)
        return button
        
    def tumUrunlerSayfasiniAc(self):
        second_window_widget = SecondWindow()
        self.setCentralWidget(second_window_widget)

    def RaporlarPage(self):
        from page.raporlar_page import SecondWindow
        window=SecondWindow()
        self.setCentralWidget(window)
        print('Raporlar sayfası açılıyor')
    
    def alinanUrunDashboardSayfasiniAc(self):
        page = AlinanUrunlerDashboard()
        self.setCentralWidget(page)

    def siparisSayfasiniAc(self):
        page = MasaSiparis()
        self.setCentralWidget(page)

    def oncekiSiparislerSayfasiniAc(self):
        page = OncekiSiparisler()
        self.setCentralWidget(page)

    def stokSayfasiniAc(self):
        page=MenuStokMain()
        self.setCentralWidget(page)

    def fatura_giris(self):
        page=FaturaGiris()
        self.setCentralWidget(page)

    def tum_faturalar(self):
        page=Faturalar()
        self.setCentralWidget(page)

    def dockWidgetOlusturma(self):
        self.dock = QtWidgets.QDockWidget("Menü", self)
        self.addDockWidget(QtCore.Qt.LeftDockWidgetArea, self.dock)
        dock_container = QtWidgets.QWidget()
        self.dock.setWidget(dock_container)
        self.dock.setMinimumWidth(250)
        self.dock.setMaximumWidth(250)
        self.dock.setStyleSheet("""
            QDockWidget {
                border: none;
            }
            QDockWidget::title {
                display: none;
            }
            QWidget {
                background-color: #121212;
            }
        """)
        title_bar = self.dock.findChild(QtWidgets.QWidget, "qt_dockwidget_titlebar")
        if title_bar:
            title_bar.hide()
        return dock_container
    
    def masa_olustur(self):
        page=MasaHome()
        self.setCentralWidget(page)
        

def app():
    app = QtWidgets.QApplication(sys.argv)
    win = MyApp()
    win.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    app()
