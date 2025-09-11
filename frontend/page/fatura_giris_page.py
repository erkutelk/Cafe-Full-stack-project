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
        self.servis.FaturayaUrunEkle(1,2)
        self.servis.FaturayaUrunEkle(2,3)
        self.servis.FaturayaUrunEkle(3,1)
        self.servis.FaturayaUrunEkle(2,1)
        self.servis.FaturayaUrunEkle(3,1)
        self.servis.fatura_kaydet()
        


    


class AlinanUrunlerService:
    FATURADAKI_URUNLER=[]
    FATURALAR_EKLEME='http://127.0.0.1:8000/api/alinan-urun/fatura'

    def FaturayaUrunEkle(self,urun_id,miktar):
        data={'urun_id':urun_id,'miktar':miktar}
        self.FATURADAKI_URUNLER.append(data)
    
    def fatura_kaydet(self):
        fatura_gonder_dicit={'urunler':self.FATURADAKI_URUNLER}
        print(fatura_gonder_dicit)




    def FaturaGiris(self, urun_id, miktar):
        url = self.FATURALAR_EKLEME
        data = {
            "urunler": [
                {"urun_id": urun_id, "miktar": miktar}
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