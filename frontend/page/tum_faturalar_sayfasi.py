import sys
from PyQt5 import QtWidgets
import requests


class Faturalar(QtWidgets.QWidget):
    PENCERE_ISMI = 'Fatura Giriş'
    PENCERE_BOYUT = (100, 100, 600, 400)

    def __init__(self, item=None):
        super().__init__()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        servis=FaturalarServis()
        print(servis.faturalar())

        

class FaturalarServis:
    def faturalar(self):
        url='http://127.0.0.1:8000/api/alinan-urun/tum-faturalar'
        response=requests.get(url=url,timeout=5)
        try:    
            return response.json()
        except requests.ConnectionError:
            return 'Bağlantı sırasında hata meydana geldi'


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Faturalar()
    window.show()
    sys.exit(app.exec_())