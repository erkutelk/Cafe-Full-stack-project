import sys
import os
from PyQt5 import QtWidgets, QtCore,QtGui
from PyQt5.QtGui import QPixmap
import requests

class AlinanUrunler(QtWidgets.QWidget):
    PENCERE_ISMI=' '
    PENCERE_BOYUT=(600,100,800,600)

    def __init__(self, item=None):
        super().__init__()
        self.item = item
        print('Sayfaya geçti', self.item)

        self.setWindowTitle(f"{AlinanUrunler.PENCERE_ISMI}")
        self.setGeometry(*AlinanUrunler.PENCERE_BOYUT)
        self.label=QtWidgets.QLabel('İsim',self)
        self.label.move(400,400)


 




    

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = AlinanUrunler()
    window.show()
    sys.exit(app.exec_())
