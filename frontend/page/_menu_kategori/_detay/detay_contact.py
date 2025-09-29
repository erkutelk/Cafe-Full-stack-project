try:
    from .detay import Ui_Form
except:
    from detay import Ui_Form
from PyQt5 import QtWidgets
import sys
from PyQt5 import QtWidgets, QtCore


class detay_page(QtWidgets.QWidget):
    data_changed = QtCore.pyqtSignal()#Bir bağlantı oluşturduk bu bağlantı çalıştığında dinleyen tüm kodlar çalışsın

    def __init__(self,id_value,parent=None):
        super().__init__(parent)
        self.servis=KategoriServis()
        self.id_value=id_value
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        response=self.servis.get(self.id_value)
        self.ui.lineEdit.setText(str(response['id']))
        self.ui.lineEdit_2.setText(response['kategoriName'])
        self.ui.label_4.setText(f'Category > Detail > {response['kategoriName']}')
        self.ui.label_4.adjustSize()
        radiubutton_isaretlenen=response['durum']
        
        aktif=self.ui.radioButton.isChecked()
        pasif=self.ui.radioButton_2.isChecked()
        durum = response['durum']
        if durum:
            self.ui.radioButton.setChecked(True)  
        else:
            self.ui.radioButton_2.setChecked(True)


        self.ui.pushButton_2.clicked.connect(lambda: self.sil_button(self.id_value))
        self.ui.pushButton.clicked.connect(lambda: self.guncelle_button(self.id_value))

    def sil_button(self,id_):
        response=self.servis.delete(id_)
        if response.status_code in (200, 204):
            self.data_changed.emit()
            self.close()

    def guncelle_button(self, id_):
        kategori_name = self.ui.lineEdit_2.text()

        # Radio button durumunu al
        if self.ui.radioButton.isChecked():
            durum = True   # veya "Aktif"
        elif self.ui.radioButton_2.isChecked():
            durum = False  # veya "Pasif"
        else:
            durum = None   # Hiçbiri seçili değilse

        response = self.servis.guncelle(id_, kategori_name, durum)
        if response.status_code in (200, 204):
            self.data_changed.emit()
            self.close()

import requests
class KategoriServis:
    def get(self,id):
        url=f'http://127.0.0.1:8000/api/kategori/{id}'
        return requests.get(url=url).json()
    
    def delete(self,id):
        url=f'http://127.0.0.1:8000/api/kategori/delete/{id}'
        return requests.delete(url=url)
    
    def guncelle(self, id, kategori_name, durum):
        data = {'kategoriName': kategori_name, 'durum': durum}
        url = f'http://127.0.0.1:8000/api/kategori/update/{id}'
        return requests.put(url=url, json=data)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = detay_page(1)
    window.show()
    sys.exit(app.exec_())
