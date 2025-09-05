import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests

class Menu_Stok_Main(QtWidgets.QWidget):
    PENCERE_ISMI = 'Menu Stok'
    PENCERE_BOYUT = (100, 100, 1000, 600)

    def __init__(self, item=None):
        super().__init__()
        self.setWindowTitle(Menu_Stok_Main.PENCERE_ISMI)
        self.setGeometry(*Menu_Stok_Main.PENCERE_BOYUT)
        self.MenuStok=MenuStokService()
        self.tumStokBilgileri()
        self.tukenemeyeYakin()


    def tumStokBilgileri(self):
        for a in self.MenuStok.tüm_stok():
            print(a)

    def tukenemeyeYakin(self):
        for a in self.MenuStok.tükenmeye_yakin():
            print(a)


class MenuStokService:
    def tüm_stok(self):
        url='http://127.0.0.1:8000/stok/'
        response=requests.get(url)
        return response.json()
    
    def tükenmeye_yakin(self):
        url='http://127.0.0.1:8000/stok-tukenmeye-yakin/'
        response=requests.get(url)
        return response.json()



if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Menu_Stok_Main()
    window.show()
    sys.exit(app.exec_())
