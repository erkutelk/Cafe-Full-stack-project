try:
    from kullanici_olustur import Ui_Form
except:
    from .kullanici_olustur import Ui_Form

from PyQt5 import QtWidgets
import sys

class KullaniciOlustur(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.ui.comboBox.clear()

        self.combobax_doldur()

        self.ui.pushButton.clicked.connect(self.kaydet)
        self.servis=kullaniciOlusturServis()

    def combobax_doldur(self):
        self.ui.comboBox.addItem('Staff','staff')
        self.ui.comboBox.addItem('Admin','admin')


    def kullanici_bilgileri(self):
        return {'username':self.ui.lineEdit.text(),
                'email':self.ui.lineEdit_2.text(),
                'password':self.ui.lineEdit_3.text(),
                'phone':self.ui.lineEdit_4.text(),
                'role':self.ui.comboBox.currentData()}

    def kaydet(self):
        try:
            data=self.kullanici_bilgileri()
            self.servis.kullanici_olustur(data)
            print('Oluşturulan Yeni Kullanıcı',data)
        except:
            print('Kullanıcı oluşturulurken hata meydana geldi')

import requests
class kullaniciOlusturServis:
    def kullanici_olustur(self,data):
        url='http://127.0.0.1:8000/users/register/'
        requests.post(url=url,data=data)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = KullaniciOlustur()
    window.show()
    sys.exit(app.exec_())
