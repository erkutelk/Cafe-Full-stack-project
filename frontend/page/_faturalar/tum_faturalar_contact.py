import sys
from PyQt5 import QtWidgets
import requests
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from page._faturalar.fatura_get_page import Fatura

try:
    from .faturalar_home_tasarim import Ui_MainWindow
except:
    from faturalar_home_tasarim import Ui_MainWindow


class Faturalar(QtWidgets.QMainWindow):
    PENCERE_ISMI = 'Faturalar'
    PENCERE_BOYUT = (100, 100, 600, 400)

    def __init__(self, item=None):
        super().__init__()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)
        
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self._tablo_load()






    def _tablo_load(self):
        self.table = self.ui.tableWidget
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID", "Fatura Tarihi", "Toplam Tutar"])
        self.table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        self.servis = FaturalarServis()
        self.faturalar = self.servis.faturalar()
        self.verileri_goster(self.faturalar)

        self.table.cellDoubleClicked.connect(self.hucre_cift_tiklandi)
        self.ui.lineEdit.textChanged.connect(self.ara) 

    def verileri_goster(self, data):
        self.table.setRowCount(len(data))
        for row, a in enumerate(data):
            self.table.setItem(row, 0, QtWidgets.QTableWidgetItem(str(a.get("id", ""))))
            self.table.setItem(row, 1, QtWidgets.QTableWidgetItem(str(a.get("fatura_tarih", ""))))
            self.table.setItem(row, 2, QtWidgets.QTableWidgetItem(str(a.get("toplam_tutar", ""))))

    def ara(self, text):
        """Backend API üzerinden arama"""
        if not text:  # boşsa tüm faturaları yükle
            self.faturalar = self.servis.faturalar()
        else:
            if text.isdigit():
                self.faturalar = self.servis.fatura_ara(id=text)
            else:
                self.faturalar = self.servis.fatura_ara(tarih=text)

        self.verileri_goster(self.faturalar)

    def hucre_cift_tiklandi(self, row, column):
        try:
            from page._faturalar.fatura_get_page import Fatura
        except:
            from .fatura_get_page import Fatura

        id_item = self.table.item(row, 0)
        if id_item:
            fatura_id = id_item.text()
            self.deger = Fatura(fatura_id)
            self.deger.show()


class FaturalarServis:
    FATURALAR_API = 'http://127.0.0.1:8000/api/alinan-urun/tum-faturalar'
    FATURA_API = 'http://127.0.0.1:8000/api/alinan-urun/fatura/'
    FATURA_ARA_API = 'http://127.0.0.1:8000/api/alinan-urun/fatura-ara/'

    def faturalar(self):
        try:
            response = requests.get(url=self.FATURALAR_API, timeout=5)
            response.raise_for_status()
            return response.json()
        except:
            return []

    def fatura(self, fatura_id):
        try:
            response = requests.get(url=f'{self.FATURA_API}{fatura_id}', timeout=5)
            return response.json()
        except:
            return {}

    def fatura_ara(self, id=None, tarih=None):
        try:
            params = {}
            if id:
                params['id'] = id
            if tarih:
                params['tarih'] = tarih

            response = requests.get(url=self.FATURA_ARA_API, params=params, timeout=5)
            response.raise_for_status()
            return response.json()
        except:
            return []


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Faturalar()
    window.show()
    sys.exit(app.exec_())
