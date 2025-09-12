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
        from fatura_get_page import Fatura
        servis=FaturalarServis()
        id_item = self.table.item(row, 0) # Ürünün fatura id bilgisini alıyoruz, sonra bu id değerini servise gönderiyoruz

        fatura_id = id_item.text()
        self.deger=Fatura(fatura_id)
        self.deger.show()
        # print(servis.fatura(fatura_id))
            


class FaturalarServis:
    FATURALAR_API='http://127.0.0.1:8000/api/alinan-urun/tum-faturalar'
    FATURA_API='http://127.0.0.1:8000/api/alinan-urun/fatura/'
    def faturalar(self):
        try:
            response = requests.get(url=self.FATURALAR_API, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.ConnectionError:
            return 'Bağlantı sırasında hata meydana geldi'
        except Exception as e:
            return str(e)
        
    def fatura(self,fatura_id):
        response=requests.get(url=f'{self.FATURA_API}{fatura_id}').json()
        return response


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Faturalar()
    window.show()
    sys.exit(app.exec_())
