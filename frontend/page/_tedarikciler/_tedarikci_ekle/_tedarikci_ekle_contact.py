try:
    from ._tedarikci_ekle_page import Ui_Form
except:
    from _tedarikci_ekle_page import Ui_Form
from PyQt5 import QtWidgets
import sys
from PyQt5 import QtWidgets, QtCore
import requests

class TedarikciEklePage(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        #Button
        self.ui.pushButton.clicked.connect(self.kaydet)


    def kaydet(self):
        sirket = self.ui.lineEdit.text()
        yetkili = self.ui.lineEdit_2.text()
        mail = self.ui.lineEdit_4.text()
        telefon = self.ui.lineEdit_3.text()
        adres = self.ui.lineEdit_5.text()
        notlar = self.ui.textEdit.toPlainText()

        servis = TedarikciEkleServis(sirket, yetkili, mail, telefon, adres, notlar)
        servis.ekle()



class TedarikciEkleServis:
    def __init__(self, sirket, yetkili, mail, telefon, adres, notlar):
        self.sirket = sirket
        self.Yetkili = yetkili
        self.mail = mail
        self.telefon = telefon
        self.Adres = adres
        self.Not = notlar

    def ekle(self):
        url = 'http://127.0.0.1:8000/api/alinan-urun/create'
        data = { 
            "Satici_ismi": self.sirket,
            "yetkili_kisi": self.Yetkili,
            "telefon_no": self.telefon,
            "mail_adresi": self.mail,
            "adres": self.Adres,
            "ozel_notlar": self.Not,
        }
        requests.post(url=url, data=data)


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = TedarikciEklePage()
    window.show()
    sys.exit(app.exec_())
