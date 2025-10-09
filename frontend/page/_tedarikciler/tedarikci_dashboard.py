import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests
import datetime

class TedarikciDesigin(QtWidgets.QMainWindow):
    PENCERE_ISMI = 'Cafe Gider Takibi'

    def __init__(self, item=None):
        super().__init__()
        try:
            from .main import Ui_MainWindow
        except:
            from main import Ui_MainWindow


        self.ui=Ui_MainWindow()
        self.ui.setupUi(self)
        self.servis=TedarikciServis()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.tedarikciler_desigin()
        self.ui.tableWidget.cellDoubleClicked.connect(self.tedarikci_id)
        self.ui.pushButton_2.clicked.connect(self.tedarikci_ekle)



    def tedarikci_ekle(self):
        from ._tedarikci_ekle._tedarikci_ekle_contact import TedarikciEklePage
        self.ekle_pencere = TedarikciEklePage()
        self.ekle_pencere.show()

    def tedarikciler_desigin(self):
            table = self.ui.tableWidget
            #Tasarımdan table widgete erişmek

            tedarikciler = self.servis.tedarikciler()

            table.setRowCount(len(tedarikciler))
            table.setColumnCount(7)
            table.setHorizontalHeaderLabels(["ID",'Company','Authorized Person','Phone Number','Email','Address','Notes'])

            for row, item in enumerate(tedarikciler):
                table.setItem(row, 0, QtWidgets.QTableWidgetItem(str(item['id'])))
                table.setItem(row, 1, QtWidgets.QTableWidgetItem(item['Satici_ismi']))
                table.setItem(row, 2, QtWidgets.QTableWidgetItem(item['yetkili_kisi']))
                table.setItem(row, 3, QtWidgets.QTableWidgetItem(item['telefon_no']))
                table.setItem(row, 4, QtWidgets.QTableWidgetItem(item['mail_adresi']))
                table.setItem(row, 5, QtWidgets.QTableWidgetItem(item['adres']))
                table.setItem(row, 6, QtWidgets.QTableWidgetItem(item['ozel_notlar']))

            table.horizontalHeader().setStretchLastSection(True)
            table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)




    def tedarikci_id(self, row, column):
        try:
            from tedarikci_detay_contact import DetayPenceresi
        except:
            from .tedarikci_detay_contact import DetayPenceresi
        #Seçtiğim satır Row seçtiğim sütün column bir 0 ıncı sütünu alıyoruz
        id_item = self.ui.tableWidget.item(row, 0)
        if id_item:
            id_ = id_item.text()
            self.detay_penceresi = DetayPenceresi(id_)

            self.detay_penceresi.silindi.connect(self.tedarikciler_desigin)#Buradaki tabloyu tetikliyoruz
            # Program ilk çalıştığında yüklenen fonkisyonlar bu değer ile çalışmasını sağlar

            self.detay_penceresi.show()


class TedarikciServis:
    def tedarikciler(self):
        url='http://127.0.0.1:8000/api/alinan-urun/list'
        response=requests.get(url=url)
        return response.json()
    
        


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = TedarikciDesigin()
    window.show()
    sys.exit(app.exec_())