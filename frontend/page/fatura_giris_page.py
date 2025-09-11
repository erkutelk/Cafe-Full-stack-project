import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests
import datetime

class AlinanUrunlerDashboard(QtWidgets.QWidget):
    PENCERE_ISMI = 'Fatura Giriş'
    PENCERE_BOYUT = (100, 100, 1200, 800)

    def __init__(self, item=None):
        super().__init__()
        self.servis=AlinanUrunlerService()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        self.daha_onceden_alinan_tum_urunler()
        self.buton=QtWidgets.QPushButton(self)

    def daha_onceden_alinan_tum_urunler(self):
        deger=self.servis.alinan_tum_urunler()
        print(deger)
        for a in deger:
            print(a)
        


    


class AlinanUrunlerService:
    FATURALAR_EKLEME='http://127.0.0.1:8000/api/alinan-urun/fatura'

    def FaturaGiris(self, urun_id, miktar, alinan_yer_id):
        url = self.FATURALAR_EKLEME
        data = {
            "urunler": [
                {"urun_id": urun_id, "miktar": miktar, "alinan_yer_id": int(alinan_yer_id)}
            ]
        }

        try:
            response = requests.post(url=url, json=data)
            return response.json()
        except Exception as e:
            print("Hata:", e)
            return None
        
    def alinan_tum_urunler(self):
        try:
            url='http://127.0.0.1:8000/api/alinan-urun/urunler'
            response=requests.get(url=url)
            data=response.json()
            if not data:
                return 'Boş yanıt döndü'
            return data
        except requests.exceptions.RequestException as e:
            return 'Hata meydana geldi'
        
        



if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = AlinanUrunlerDashboard()
    window.show()
    sys.exit(app.exec_())