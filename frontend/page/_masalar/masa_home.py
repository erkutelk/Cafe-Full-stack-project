import sys
from PyQt5 import QtWidgets

from masa_ekle_page import MasaEkleServis

class MenuStokMain(QtWidgets.QWidget):
    PENCERE_ISMI = 'Masa'
    PENCERE_BOYUT = (100, 100, 1600, 1000)

    def __init__(self):
        super().__init__()
        self.servis = MasaEkleServis()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        
        # Ana layout
        self.main_layout = QtWidgets.QHBoxLayout(self)


        print(self.servis.MasaList())

        # Her masa için ayrı GroupBox
        for a in self.servis.MasaList():
            group_box = QtWidgets.QGroupBox(f"")
            group_box.setStyleSheet('background-color:#8b8b8b; border-radius:12px;')    # Groupbox oluşturamk iin kullanıyoruz
            group_layout = QtWidgets.QVBoxLayout()


            label = QtWidgets.QLabel(f"Durum: {a['durum']}")
            masaNumarasi_label = QtWidgets.QLabel(f"Masa Numarası: {a['masaNumarası']}")       
            button=QtWidgets.QPushButton('Detay')
            button.setStyleSheet('background-color:white;')
            button.setMaximumHeight(150)

            group_layout.addWidget(label)                                  
            group_layout.addWidget(masaNumarasi_label)                                
            group_layout.addWidget(button)

            group_box.setLayout(group_layout)                               
            group_box.setMinimumSize(150, 100)  # minimum boyut
            group_box.setMaximumSize(300, 200)  # maksimum boyut
            self.main_layout.addWidget(group_box)
            button.clicked.connect(lambda checked, num=a['masaNumarası']: self.button_connect(num))

    def button_connect(self,numara):
        print(f'--{numara} Butonuna tıklandı')
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuStokMain()
    window.show()
    sys.exit(app.exec_())
