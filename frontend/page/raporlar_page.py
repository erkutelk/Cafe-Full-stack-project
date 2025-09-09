import sys
import requests
from PyQt5 import QtWidgets, QtCore, QtGui


class RaporlarApiServis:
    def Masalar(self):
        '''Toplam Masa Sayısı'''
        url='http://127.0.0.1:8000/masa-sayisi/'
        response=requests.get(url=url)
        return response.json()
    
    def en_cok_siparis_verilen_günler(self):
        url='http://127.0.0.1:8000/siparisler/'
        response=requests.get(url=url)
        return response.json()
    
    def en_cok_oturulan_masa(self):
        url='http://127.0.0.1:8000/en-cok-siparis-verilen-masa/'
        response=requests.get(url=url)
        return response.json()
    
    def ortalama_günlük_gelen_musteri_sayisi(self):
        url='http://127.0.0.1:8000/ortalama-gelen-musteri-sayisi/'
        response=requests.get(url=url)
        return response.json()



class SecondWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Raporlar")
        self.setGeometry(200, 100, 1600, 950)
        self.Masa_sayilari()
        self.en_fazla_siparis_verilen_gün()
        self.en_cok_oturulan_masa()
        self.ortalama_Gelen_musteri_sayisi()

    def Masa_sayilari(self):
        servis=RaporlarApiServis()
        masalar=servis.Masalar()
        y=0
        for a in masalar:
            masaID = QtWidgets.QLabel(f'MasaID:{str(a['id'])}', self)
            masaID.move(50,int(y))

            masaNumarası = QtWidgets.QLabel(f'Masa Numarası:{str(a['masaNumarası'])}', self)
            masaNumarası.move(120,int(y))

            masadurum = QtWidgets.QLabel(f'Durum:{str(a['durum'])}', self)
            masadurum.move(280,int(y))
            y+=35

    def en_cok_oturulan_masa(self):
        servis=RaporlarApiServis()
        cevap=servis.en_cok_oturulan_masa()
        masa_id=cevap['En çok sipariş verilen masa id']
        adet=cevap['Kaç Kez Tekrar etti']
        print(masa_id)
        print(adet)

        masa=QtWidgets.QLabel('Masa ID',self)
        masa.move(1000,50)


        masa=QtWidgets.QLabel(f'{masa_id}',self)
        masa.move(1070,50)


        
        masa=QtWidgets.QLabel('Masa Numarası',self)
        masa.move(1100,50)


        masa=QtWidgets.QLabel(f'{masa_id}',self)
        masa.move(1200,50)


    
    def en_fazla_siparis_verilen_gün(self):
        servis=RaporlarApiServis()
        response=servis.en_cok_siparis_verilen_günler()

        siparis_edilen_gün=QtWidgets.QLabel('En çok sipariş verilen gün',self)
        siparis_edilen_gün.move(500,50)

        siparis_edilen_gün=QtWidgets.QLabel('En çok sipariş verilen gün',self)
        siparis_edilen_gün.move(500,100)

        en_cok_siparis_verilen_gün=response['En çok sipariş verilen gün']
        en_az_siparis_verilen_gün=response['En az sipariş verilen gün']

        siparis_cok=QtWidgets.QLabel(str(en_cok_siparis_verilen_gün),self)
        siparis_cok.move(700,50)


        siparis_az=QtWidgets.QLabel(str(en_az_siparis_verilen_gün),self)
        siparis_az.move(700,100)


    def ortalama_Gelen_musteri_sayisi(self):
        servis=RaporlarApiServis()
        deger=servis.ortalama_günlük_gelen_musteri_sayisi()

        for tarih,sayi in deger.items():
            tarih_label=QtWidgets.QLabel(tarih,self)
            tarih_label.move(1500,200)

            adet_label=QtWidgets.QLabel(str(sayi),self)
            adet_label.move(1500,300)

            print(tarih,'-----',sayi)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = SecondWindow()
    window.show()
    sys.exit(app.exec_())