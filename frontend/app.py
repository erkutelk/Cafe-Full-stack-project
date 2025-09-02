from PyQt5 import QtWidgets, QtCore
import sys
from main import Ui_MainWindow
from page.tum_urunler_page import SecondWindow
from page.urun_ekleme_page import urunEkleme  

#! pyuic5 -x main.ui -o main.py

#! python manage.py flush
# Tüm veritabanı kayıtlarını siler
# AUTO_INCREMENT değerlerini sıfırlar
# Test verilerini yüklemeden temiz bir veritabanı bırakmak için kullanılır

class MyApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.showMaximized()

        
        self.dock_container = self.dockWidgetOlusturma()#Dockun içine bunları koymak için kullanılır
        self.tum_urunler_btn = self._create_button('Tüm Ürünler', self.dock_container, (10, 80), self.tum_urunler)
        self.alinanUrunler_btn = self._create_button('Alınan Ürünler', self.dock_container, (10, 150), self.alinanUrunler)
        self.alinanUrunDashboard_btn = self._create_button('Dashboard Alınan Ürünler', self.dock_container, (10, 220), self.alinanUrunDashboard)
        self.siparis = self._create_button('Sipariş', self.dock_container, (10, 290), self.siparis_page)
        self.oncekiSiparisler_btn = self._create_button('Önceki Siparişler', self.dock_container, (10, 360), self.oncekiSiparisler)

    def _create_button(self, text, parent, konum, callback):
        button = QtWidgets.QPushButton(text, parent)
        button.setStyleSheet("""
        QPushButton {
            background-color: #662efe;
            color: white;
            border-radius: 10px;
            font-size: 12px;   /* Yazı boyutu */
            font-weight: bold; /* (Opsiyonel) Yazıyı kalın yapar */
        }""")
        button.move(*konum)
        button.resize(191, 61)
        button.clicked.connect(callback)
        button.show()
        return button

    def tum_urunler(self):
        #Ekrandaki çerçevelerin kalması için kullandık
        second_window_widget = SecondWindow()
        self.setCentralWidget(second_window_widget)

    def urun_ekleme(self):
        second_window_widget = urunEkleme()
        self.setCentralWidget(second_window_widget)

    def alinanUrunler(self):
        from page.alinan_urun_ekleme_page import AlinanUrunler
        AlinanUrunlerPage = AlinanUrunler()
        self.setCentralWidget(AlinanUrunlerPage)

    def alinanUrunDashboard(self):
        from page.alinan_urun_dashboard import AlinanUrunlerDashboard
        page = AlinanUrunlerDashboard()
        self.setCentralWidget(page)

    def siparis_page(self):
        from page.masaya_urun_ekleme_page import MasaSiparis
        page=MasaSiparis()
        self.setCentralWidget(page)


    def oncekiSiparisler(self):
        from page.onceki_siparisler_page import OncekiSiparisler
        page=OncekiSiparisler()
        self.setCentralWidget(page)

    
    def dockWidgetOlusturma(self):
        self.dock = QtWidgets.QDockWidget(" ", self)
        self.addDockWidget(QtCore.Qt.LeftDockWidgetArea, self.dock)

        dock_container = QtWidgets.QWidget()
        self.dock.setWidget(dock_container)
        self.dock.setMaximumWidth(200)
        self.dock.setMinimumWidth(200)
        # self.dock.setFloating(True)# Sayfanın her yerde yüzüşünü sağlar
        self.dock.setStyleSheet('background-color: #160042; color: white;')

        return dock_container
    

def app():
    app = QtWidgets.QApplication(sys.argv)
    win = MyApp()
    win.show()
    sys.exit(app.exec_())

app()
