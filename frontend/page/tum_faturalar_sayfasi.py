import sys
from PyQt5 import QtWidgets
import requests


class Faturalar(QtWidgets.QWidget):
    PENCERE_ISMI = 'Faturalar'
    PENCERE_BOYUT = (100, 100, 600, 400)

    def __init__(self, item=None):
        super().__init__()
        self.setWindowTitle(self.PENCERE_ISMI)
        self.setGeometry(*self.PENCERE_BOYUT)

        self.layout = QtWidgets.QVBoxLayout(self)#Çerçeve

        self.table = QtWidgets.QTableWidget()

        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID", "Fatura Tarihi", "Toplam Tutar"])
        self.layout.addWidget(self.table)
        servis = FaturalarServis()
        faturalar = servis.faturalar()

        self.table.setRowCount(len(faturalar))  # Satır sayısı kadar

        for row, a in enumerate(faturalar):
            self.table.setItem(row, 0, QtWidgets.QTableWidgetItem(str(a.get("id", ""))))
            self.table.setItem(row, 1, QtWidgets.QTableWidgetItem(str(a.get("fatura_tarih", ""))))
            self.table.setItem(row, 2, QtWidgets.QTableWidgetItem(str(a.get("toplam_tutar", ""))))

        self.table.cellDoubleClicked.connect(self.hucre_cift_tiklandi)

    def hucre_cift_tiklandi(self, row, column):
        # row tıklanan satır
        # column tıklanan sütun

        id_item = self.table.item(row, 0) 
        tarih_item = self.table.item(row, 1)  
        tutar_item = self.table.item(row, 2) 

        if id_item and tarih_item and tutar_item:
            fatura_id = id_item.text()
            fatura_tarih = tarih_item.text()
            toplam_tutar = tutar_item.text()


class FaturalarServis:
    FATURALAR_API='http://127.0.0.1:8000/api/alinan-urun/tum-faturalar'
    
    def faturalar(self):
        try:
            response = requests.get(url=self.FATURALAR_API, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.ConnectionError:
            return 'Bağlantı sırasında hata meydana geldi'
        except Exception as e:
            return str(e)


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Faturalar()
    window.show()
    sys.exit(app.exec_())
