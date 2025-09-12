import sys
from PyQt5 import QtWidgets
import requests
from tum_faturalar_sayfasi import FaturalarServis

class Fatura(QtWidgets.QWidget):
    PENCERE_ISMI = 'Faturalar'
    PENCERE_BOYUT = (100, 100, 1920, 1080)

    def __init__(self, item=None,parent=None):
        super().__init__()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.showMaximized()
        self.get_id(item)

    def get_id(self,id):
        servis=FaturalarServis()
        print(servis.fatura(id))
        
        
        


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Fatura()
    window.show()
    sys.exit(app.exec_())
