from PyQt5 import QtWidgets, QtGui, QtCore

class MasaEkle(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Masa Ekle")
        self.resize(400, 220)
        self.center_window()
        self.setStyleSheet("background-color: #e0f7fa;")
        self.page_main()

    def center_window(self):
        qr = self.frameGeometry()
        cp = QtWidgets.QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

    def page_main(self):
        main_layout = QtWidgets.QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(30, 30, 30, 30)

        numara_label = QtWidgets.QLabel('Masa numarasını giriniz')
        numara_label.setFont(QtGui.QFont("Arial", 11, QtGui.QFont.Bold))
        self.numara_input = QtWidgets.QLineEdit()
        self.numara_input.setPlaceholderText("Masa numarası")
        self.numara_input.setFixedHeight(35)
        self.numara_input.setStyleSheet("""
            QLineEdit {
                border: 2px solid #4dd0e1;
                border-radius: 8px;
                padding-left: 8px;
                background-color: #ffffff;
            }
            QLineEdit:focus {
                border: 2px solid #00acc1;
            }
        """)

        # Ekle butonu
        btn_ekle = QtWidgets.QPushButton('Ekle')
        btn_ekle.setFixedHeight(40)
        btn_ekle.setStyleSheet("""
            QPushButton {
                background-color: #00bfa5;
                color: white;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #009e86;
            }
        """)
        btn_ekle.clicked.connect(self.kaydet)
        main_layout.addWidget(numara_label)
        main_layout.addWidget(self.numara_input)
        main_layout.addStretch(1)
        main_layout.addWidget(btn_ekle)

        self.setLayout(main_layout)
        servis=MasaEkleServis()
        # print(servis.MasaList())

    def kaydet(self):
        text=self.numara_input.text()
        kaydet=MasaEkleServis()
        print(kaydet.MasaEkle(text))


import requests
class MasaEkleServis:
    MASA_EKLE='http://127.0.0.1:8000/api/siparis-olusturma/masa-olustur/'
    MASA_LIST='http://127.0.0.1:8000/api/siparis-olusturma/masa-list/'

    def MasaEkle(self,masa_numarasi):
        try:
            masa_numarasi=int(masa_numarasi)
            data={'masaNumarası':masa_numarasi,'durum':1}
            response=requests.post(url=self.MASA_EKLE,data=data)
            return 'Eklendi',response.json()
        
        except ValueError:
            return f'Lutfen girdiginiz bu degeri sayi cinsinden yaziniz : {masa_numarasi}'
        
        except Exception as e:
            return('hata',e)
        
    
    def MasaList(self):
        try:
            response=requests.get(url=self.MASA_LIST)
            return response.json()        
        except:
            return 'hata meydana geldi'


if __name__ == '__main__':
    app = QtWidgets.QApplication([])
    window = MasaEkle()
    window.show()
    app.exec_()
