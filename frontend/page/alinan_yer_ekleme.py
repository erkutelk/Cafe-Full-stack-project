from PyQt5 import QtWidgets, QtGui, QtCore
import requests

class AlinanYerEkle(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Menü Ekle")
        self.setGeometry(500, 100, 500, 650)
        self.setStyleSheet("background-color: #f8f9fa; font-family: 'Segoe UI';")
        self.AlinanYerEkleme()

        self.kaydet_btn = QtWidgets.QPushButton('Kaydet', self)

        
        # Kaydet connect
        self.kaydet_btn.clicked.connect(self.kaydet)
        

    def AlinanYerEkleme(self):
        self.alinan_yer = QtWidgets.QLineEdit(self)
        self.alinan_yer.move(50, 100) 
        self.alinan_yer.resize(200, 30)


    def kaydet(self):
            servis = AlinanYerServis()
            response = servis.ekle(self.alinan_yer.text())
            if response.status_code == 200:
                QtWidgets.QMessageBox.information(self, "Başarılı", "Satıcı başarıyla eklendi!")
            else:
                QtWidgets.QMessageBox.warning(self, "Hata", f"Satıcı eklenemedi! ({response.status_code})")
    


class AlinanYerServis:
    def ekle(self,text):
        url='http://127.0.0.1:8000/api/alinan-urun/create'
        data={'Satici_ismi':text}
        response=requests.post(url=url,data=data)
        return response

        
    


if __name__ == '__main__':
    app = QtWidgets.QApplication([])
    window = AlinanYerEkle()
    window.show()
    app.exec_()
