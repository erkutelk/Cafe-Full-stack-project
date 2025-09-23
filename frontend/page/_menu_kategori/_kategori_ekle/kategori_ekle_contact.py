try:
    from kategori_ekle import Ui_Form
except:
    from .kategori_ekle import Ui_Form


from PyQt5 import QtWidgets
import sys

class MenuKategoriIletisim(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.servis=MenuKategoriEkleServis()

        self.ui.pushButton.clicked.connect(self._create_kategori)

    def _create_kategori(self):
        kategori_ismi=self.ui.lineEdit
        kategori_durum_aktif=self.ui.radioButton
        kategori_durum_pasif=self.ui.radioButton_2
        if kategori_durum_aktif.isChecked():
            data={
                'kategoriName':kategori_ismi.text(),
                'durum':True
            }
            print('Gönderilen Veri',data)

        elif kategori_durum_pasif.isChecked():
            data={
                'kategoriName':kategori_ismi.text(),
                'durum':False
            }
            print('Gönderilen Veri',data)

        self.servis.menuKategoriEkle(data)





import requests
class MenuKategoriEkleServis:
    url='http://127.0.0.1:8000/api/kategori'
    def menuKategoriEkle(self,data):
        try:
            url='http://127.0.0.1:8000/api/kategori/create'
            requests.post(url=url,data=data)
        except Exception as e:
            print('Hata meydana geldi',e)
  


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuKategoriIletisim()
    window.show()
    sys.exit(app.exec_())
