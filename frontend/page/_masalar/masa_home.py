import sys
from PyQt5 import QtWidgets

class MasaHome(QtWidgets.QWidget):
    PENCERE_ISMI = 'Masa'
    PENCERE_BOYUT = (100, 100, 1600, 1000)

    def __init__(self):
        super().__init__()
        self.secilen_idler = []  # <-- buraya ekledik

        self.servis = MasaHomeServis()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        
        
        # Ana layout
        self.main_layout = QtWidgets.QHBoxLayout(self)
    
        # Her masa için ayrı GroupBox
        yeni_masa_ekle=QtWidgets.QPushButton('Masa Ekle',self)
        yeni_masa_ekle.clicked.connect(self.masa_ekle_fun)


        secilen_id_sil=QtWidgets.QPushButton('Masa sil',self)
        secilen_id_sil.clicked.connect(self.masa_sil)
        

        for a in self.servis.MasaList():
            group_box = QtWidgets.QGroupBox(f"")
            group_box.setStyleSheet('background-color:#8b8b8b; border-radius:12px;')    # Groupbox oluşturamk iin kullanıyoruz

            #Groupbox içindeki alt alta getirmek için kullanılır
            group_layout = QtWidgets.QVBoxLayout()
            
            label = QtWidgets.QLabel(f"Durum: {str(a['durum'])}")
            masaNumarasi_label = QtWidgets.QLabel(f"Masa Numarası: {a['masaNumarası']}")       
            button=QtWidgets.QPushButton('Detay')
            button.setStyleSheet('background-color:white;')
            button.setMaximumHeight(150)
            combobax=QtWidgets.QCheckBox(self)

            combobax.setProperty("masa_id", a['masaNumarası'])  # bir id değerini checkboxın içine eklemek için bunu kullandık
            combobax.stateChanged.connect(self.checkbox_degisti)

            button_guncelle=QtWidgets.QPushButton('Güncelle')
            button_guncelle.setStyleSheet('background-color:white;')
            button_guncelle.setMaximumHeight(150)


            #Groupbox içindeki veriler
            group_layout.addWidget(combobax)
            group_layout.addWidget(label)                                  
            group_layout.addWidget(masaNumarasi_label)                                
            group_layout.addWidget(button)
            group_layout.addWidget(button_guncelle)

            group_box.setLayout(group_layout)                               
            group_box.setMinimumSize(150, 100)  # minimum boyut
            group_box.setMaximumSize(300, 200)  # maksimum boyut

            self.main_layout.addWidget(group_box)
            button.clicked.connect(lambda checked, num=a['masaNumarası']: self.button_connect(num))



    # Checkbox işartelendiğinde işaretlenen veririn id değerini almak için kullanılıyor
    def checkbox_degisti(self, state):
        
        checkbox = self.sender()
        masa_id = checkbox.property("masa_id")
        if state == 2:
            print(f"Masa {masa_id} işaretlendi")
            self.secilen_idler.append(masa_id)
        else:
            print(f"Masa {masa_id} işareti kaldırıldı")
            self.secilen_idler.remove(masa_id)
    def button_connect(self,numara):
        print(f'--{numara} Butonuna tıklandı')


    def masa_ekle_fun(self):
        from page._masalar.masa_ekle_page import MasaEkle
        self.ekle_pencere = MasaEkle()
        self.ekle_pencere.show()

    def masa_sil(self):
        print(self.secilen_idler)


import requests
class MasaHomeServis:
    MASA_LIST='http://127.0.0.1:8000/api/siparis-olusturma/masa-list/'
    def MasaList(self):
        try:
            response=requests.get(url=self.MASA_LIST)
            return response.json()        
        except:
            return 'hata meydana geldi'
        
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MasaHome()
    window.show()
    sys.exit(app.exec_())
