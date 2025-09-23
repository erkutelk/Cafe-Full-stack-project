try:
    from .detay import Ui_Form
except:
    from detay import Ui_Form
from PyQt5 import QtWidgets
import sys

class detay_page(QtWidgets.QWidget):
    def __init__(self,id_value,parent=None):
        super().__init__(parent)
        self.servis=KategoriServis()
        self.id_value=id_value
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        response=self.servis.get_kategori(self.id_value)
        self.ui.lineEdit.setText(str(response['id']))
        self.ui.lineEdit_2.setText(response['kategoriName'])
        self.ui.lineEdit_3.setText(str(response['durum']))


        self.ui.pushButton_2.clicked.connect(lambda: self.sil_button(self.id_value))

    def sil_button(self,id_):
        response=self.servis.delete_kategori(id_)
        print(response)

import requests
class KategoriServis:
    def get_kategori(self,id):
        url=f'http://127.0.0.1:8000/api/kategori/{id}'
        return requests.get(url=url).json()
    
    def delete_kategori(self,id):
        url=f'http://127.0.0.1:8000/api/kategori/delete/{id}'
        return requests.delete(url=url)
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = detay_page(1)
    window.show()
    sys.exit(app.exec_())
