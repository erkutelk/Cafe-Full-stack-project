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
        
        self.ui.pushButton.clicked.connect(self.tum_urunler)
        self.ui.pushButton.setText('Tüm ürünler')
        self.ui.alinan_urunler_btn.setText('Alinan Urunler')

        self.ui.urun_ekleme_btn.clicked.connect(self.urun_ekleme)
        self.dock = None
        self.showMaximized()
        self.ui.alinan_urunler_btn.clicked.connect(self.alinanUrunler)

        self.ui.alinan_urunler_btn_2.clicked.connect(self.alinanUrunDashboard)

    def tum_urunler(self):
        #Ekrandaki çerçevelerin kalması için kullandık
        second_window_widget = SecondWindow()
        self.setCentralWidget(second_window_widget)

    def urun_ekleme(self):
        second_window_widget = urunEkleme()
        self.setCentralWidget(second_window_widget)

    def alinanUrunler(self):
        from page.alinan_urun_ekleme_page import AlinanUrunler
        AlinanUrunlerPage=AlinanUrunler()
        self.setCentralWidget(AlinanUrunlerPage)

    def alinanUrunDashboard(self):
        from page.alinan_urun_dashboard import AlinanUrunlerDashboard
        page=AlinanUrunlerDashboard()
        self.setCentralWidget(page)

def app():
    app = QtWidgets.QApplication(sys.argv)
    win = MyApp()
    win.show()
    sys.exit(app.exec_())

app()
