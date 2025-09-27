try:
    from kullanici_olustur import Ui_Form
except:
    from .kullanici_olustur import Ui_Form

from PyQt5 import QtWidgets
import sys

class MenuKategoriHome(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.kaydet)

        self.servis=kullaniciOlusturServis()
        # Program başlatıldığında combobaxta bunlar gözüksün
        self.ui.comboBox.addItem('Staff','staff')
        self.ui.comboBox.addItem('Admin','admin')


    def kullanici_bilgileri(self):
        secilen_data = self.ui.comboBox.currentData()
        return {'username':self.ui.lineEdit.text(),
                'email':self.ui.lineEdit_2.text(),
                'password':self.ui.lineEdit_3.text(),
                'phone':self.ui.lineEdit_4.text(),
                'role':secilen_data}

    def kaydet(self):
        data=self.kullanici_bilgileri()
        print(data)
        self.servis.kullanici_olustur(data)  # doğru çağrı

import requests
class kullaniciOlusturServis:
    def kullanici_olustur(self,data):
        url='http://127.0.0.1:8000/users/register/'
        requests.post(url=url,data=data)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuKategoriHome()
    window.show()
    sys.exit(app.exec_())
