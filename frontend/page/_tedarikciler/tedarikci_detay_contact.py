


from PyQt5 import QtWidgets,QtCore
import sys
try:
    from tedarikci_detay import Ui_Form
except: from .tedarikci_detay import Ui_Form

class DetayPenceresi(QtWidgets.QWidget):
    silindi=QtCore.pyqtSignal()#Silidni Sinyali açtık

    def __init__(self, id_, parent=None):
        super().__init__(parent)
        self.id = id_
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.servis = TedarikciDetayServis(self.id)
        response_api = self.servis.tedarikci()

        id_value = response_api['id']
        Satici_ismi = response_api['Satici_ismi']
        yetkili_kisi = response_api['yetkili_kisi']
        telefon_no = response_api['telefon_no']
        mail_adresi = response_api['mail_adresi']
        adres = response_api['adres']
        ozel_notlar = response_api['ozel_notlar']

        self.ui.lineEdit.setText(str(id_value))
        self.ui.lineEdit_2.setText(str(Satici_ismi))
        self.ui.lineEdit_3.setText(str(yetkili_kisi))
        self.ui.lineEdit_4.setText(str(telefon_no))
        self.ui.lineEdit_5.setText(str(mail_adresi))
        self.ui.lineEdit_6.setText(str(adres))
        self.ui.lineEdit_7.setText(str(ozel_notlar))

        self.ui.pushButton.clicked.connect(self.kaydet)
        self.ui.pushButton_2.clicked.connect(self.sil)


    def kaydet(self):
        print(f"{self.id} kaydedildi")
        data={
            'Satici_ismi':self.ui.lineEdit_2.text(),
            'yetkili_kisi':self.ui.lineEdit_3.text(),
            'telefon_no':self.ui.lineEdit_4.text(),
            'mail_adresi':self.ui.lineEdit_5.text(),
            'adres':self.ui.lineEdit_6.text(),
            'ozel_notlar':self.ui.lineEdit_7.text(),
        }
        self.servis.tedarikci_guncelle(data)
        self.silindi.emit()


    def sil(self):
        print(f"{self.id} silindi")
        self.servis.tedarikci_sil()
        self.silindi.emit()
        self.close()  


import requests
class TedarikciDetayServis():
    def __init__(self,id_):
        self.id=id_

    def tedarikci(self):
        url = f'http://127.0.0.1:8000/api/alinan-urun/tedarikci/{self.id}'
        response = requests.get(url=url)
        return response.json()
    
    def tedarikci_sil(self):
        url = f'http://127.0.0.1:8000/api/alinan-urun/delete/{self.id}'
        response = requests.delete(url=url)
        return response.json()
    
    def tedarikci_guncelle(self,data):
        url = f'http://127.0.0.1:8000/api/alinan-urun/guncelle/{self.id}'
        response = requests.put(url=url,data=data)
        return response.json()

    






if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = DetayPenceresi(1)
    window.show()
    sys.exit(app.exec_())
