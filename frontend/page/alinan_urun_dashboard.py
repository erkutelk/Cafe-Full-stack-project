import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests
class AlinanUrunlerDashboard(QtWidgets.QWidget):
    PENCERE_ISMI='Alınan Ürünler Dashboard'
    PENCERE_BOYUT=(100, 100, 800, 400)

    def __init__(self, item=None):
        super().__init__()
        self.setWindowTitle(f"{AlinanUrunlerDashboard.PENCERE_ISMI}")
        self.setGeometry(*AlinanUrunlerDashboard.PENCERE_BOYUT)


        #Üsteki Kartlar
        gunlukHarcalama=gunlukHarcalama=self.alinan_urun_giderler()['gunlukHarcalama']
        AylıkHarcanan=gunlukHarcalama=self.alinan_urun_giderler()['AylıkHarcanan']
        ortalama=gunlukHarcalama=self.alinan_urun_giderler()['ortalama']
        self.gunluk_card = self._create_card('Günlük Toplam', 'white', 100, 50,gunlukHarcalama)
        self.ay_card = self._create_card('Bu Ay Toplam', 'white', 550, 50,AylıkHarcanan)
        self.ortalama_card = self._create_card('Ortalama Harcama', 'white', 1000, 50,ortalama)


    def _create_card(self, text, renk, x, y,value_get):
        """Üsteki Kartlar"""
        frame = QtWidgets.QFrame(self)
        frame.setGeometry(x-20, y, 400, 150)
        frame.setStyleSheet(f"""background-color: {renk};border-radius: 15px;""")

        label = QtWidgets.QLabel(text, frame)
        label.setAlignment(QtCore.Qt.AlignCenter)
        label.setGeometry(10, 10, 250, 30)
        font = label.font()
        font.setPointSize(12)
        font.setBold(True)
        label.setFont(font)

        value_label = QtWidgets.QLabel(f"{value_get:.3f}₺", frame)
        value_label.setAlignment(QtCore.Qt.AlignCenter)
        value_label.setGeometry(10, 60, 180, 50)
        font2 = value_label.font()
        font2.setPointSize(16)
        font2.setBold(True)
        value_label.setFont(font2)

        return frame
    
            

    def alinan_urun_giderler(self):
        import datetime
        bugun = datetime.datetime.today()
        gunluk = bugun.strftime("%Y-%m-%d")  
        yil_ay = bugun.strftime("%Y-%m")

        deger=self.gunlukToplamFaturaApi()

        gunluk_harcanan = 0
        aylik_harcanan = 0

        for a in deger:
            if a['tarih'] == gunluk:
                gunluk_harcanan += float(a['günlük_toplam'])
            if a['tarih'].startswith(yil_ay):
                aylik_harcanan += float(a['günlük_toplam'])

        gunler = [a for a in deger if a['tarih'].startswith(yil_ay)]
        ortalama = aylik_harcanan / len(gunler) if gunler else 0
        raporlar={'gunlukHarcalama':round(gunluk_harcanan,2),'AylıkHarcanan':round(aylik_harcanan,2),'ortalama':round(ortalama,2)}
        
        return raporlar
    
    
    def gunlukToplamFaturaApi(self):
        url = 'http://127.0.0.1:8000/api/alinan-urun/urunler/gunluk-toplam-fatura'
        response = requests.get(url)
        try:
            deger = response.json()
        except ValueError:
            print("API boş veya geçersiz JSON döndü")
            deger = {} 

        return deger
    
    

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = AlinanUrunlerDashboard('Dashboard')
    window.show()
    sys.exit(app.exec_())
