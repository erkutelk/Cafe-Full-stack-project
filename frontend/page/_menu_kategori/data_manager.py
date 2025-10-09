try:
    from .main import Ui_Form
except:
    from main import Ui_Form

try:
    from ._detay.detay_contact import detay_page as detayUi
except:
    from _detay.detay_contact import detay_page as detayUi

try:
    from ._kategori_ekle.kategori_ekle_contact import MenuKategoriIletisim

except:
    from _kategori_ekle.kategori_ekle_contact import MenuKategoriIletisim


from PyQt5 import QtWidgets
import sys

from PyQt5 import QtWidgets, QtGui, QtCore
import requests

class MenuKategoriHome(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.servis = MenuKategoriServis()

        self.table_load_data()
        self._tablo_widget_value()

        self.ui.pushButton.clicked.connect(self.EkleKategoriCard)

    def table_load_data(self):
        """Tüm apiden gelen veriler"""
        self.tamami = self.servis.get('')
        self.aktif_data = self.servis.get('?durum=aktif')
        self.pasif_data = self.servis.get('?durum=pasif')

    def _tablo_widget_value(self):
        self._tablo_hazirla(self.ui.tableWidget)
        self._tablo_hazirla(self.ui.tableWidget_2)
        self._tablo_hazirla(self.ui.tableWidget_3)

        self.tabloDoldur(self.tamami, self.ui.tableWidget)
        self.tabloDoldur(self.aktif_data, self.ui.tableWidget_2)
        self.tabloDoldur(self.pasif_data, self.ui.tableWidget_3)

    def _tablo_hazirla(self, table):
        table.setColumnCount(6)
        table.setHorizontalHeaderLabels(['Seç', 'ID', 'Kategori Adı', 'Durum', 'Düzenle', 'Sil'])
        table.setAlternatingRowColors(True)
        table.setStyleSheet("""
            QTableWidget {
                alternate-background-color: #f9f9f9;
                background-color: #ffffff;
                gridline-color: #d0d0d0;
                font-size: 13px;
            }
            QHeaderView::section {
                background-color: #ececec;
                font-weight: bold;
                padding: 5px;
                border: none;
            }
            QTableWidget::item {
                padding: 6px;
            }
        """)
        table.verticalHeader().setVisible(False)
        table.horizontalHeader().setStretchLastSection(True)
        table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        table.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        table.setShowGrid(True)

    def tabloDoldur(self, veriler, table):
        table.setRowCount(len(veriler))
        for i, veri in enumerate(veriler):
            # Checkbox sütunu
            checkbox = QtWidgets.QCheckBox()
            checkbox.setProperty("id", veri['id'])
            checkbox.stateChanged.connect(self.checkbox_degisti)
            checkbox_layout = QtWidgets.QHBoxLayout()
            checkbox_layout.addWidget(checkbox)
            checkbox_layout.setAlignment(QtCore.Qt.AlignCenter)
            widget_checkbox = QtWidgets.QWidget()
            widget_checkbox.setLayout(checkbox_layout)
            table.setCellWidget(i, 0, widget_checkbox)

            # ID
            table.setItem(i, 1, QtWidgets.QTableWidgetItem(str(veri['id'])))
            # Kategori Adı
            table.setItem(i, 2, QtWidgets.QTableWidgetItem(veri['kategoriName']))
            # Durum
            table.setItem(i, 3, QtWidgets.QTableWidgetItem(str(veri['durum'])))

            # Düzenle butonu
            btn_duzenle = QtWidgets.QPushButton()
            btn_duzenle.setIcon(QtGui.QIcon.fromTheme("document-edit"))
            btn_duzenle.setToolTip("Düzenle")
            btn_duzenle.setProperty("id", veri['id'])
            btn_duzenle.setStyleSheet("QPushButton { border: none; }")
            btn_duzenle.clicked.connect(self._duzenle_clicked)
            table.setCellWidget(i, 4, btn_duzenle)

            # Sil butonu
            btn_sil = QtWidgets.QPushButton()
            btn_sil.setIcon(QtGui.QIcon.fromTheme("edit-delete"))
            btn_sil.setToolTip("Sil")
            btn_sil.setProperty("id", veri['id'])
            btn_sil.setStyleSheet("QPushButton { border: none; }")
            btn_sil.clicked.connect(self._sil_clicked)
            table.setCellWidget(i, 5, btn_sil)

            table.setRowHeight(i, 35)

    def checkbox_degisti(self, state):
        checkbox = self.sender()
        masa_id = checkbox.property("id")
        if state == 2:
            print(f"Masa {masa_id} işaretlendi")
        else:
            print(f"Masa {masa_id} işareti kaldırıldı")

    def _duzenle_clicked(self):
        btn = self.sender()
        masa_id = btn.property("id")
        self.deger_widget = detayUi(masa_id)
        self.deger_widget.data_changed.connect(self.tablo_yukle)
        self.deger_widget.show()

    def _sil_clicked(self):
        btn = self.sender()
        masa_id = btn.property("id")
        url = f'http://127.0.0.1:8000/api/kategori/delete/{masa_id}'
        response = requests.delete(url=url)
        if response.status_code in (200, 204):
            self.tablo_yukle()
        else:
            QtWidgets.QMessageBox.warning(self, "Hata", f"Silme başarısız: {response.status_code}")

    def EkleKategoriCard(self):
        self.deger_widget = MenuKategoriIletisim()
        self.deger_widget.show()

    def tablo_yukle(self):
        self.table_load_data()
        self._tablo_widget_value()

class MenuKategoriServis:
    def get(self, text):
        url = f'http://127.0.0.1:8000/api/kategori/{text}'
        response = requests.get(url=url)
        return response.json()

import requests
class MenuKategoriServis:
    def get(self,text):
        url=f'http://127.0.0.1:8000/api/kategori/{text}'
        response=requests.get(url=url)
        return response.json()


#Proje çalışmıyor projenin çalışması için 
# C:\Users\erkut\Cafe-Projects\frontend\page\_menu_kategori
# Dizinine girilmesi gerekiyor
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuKategoriHome()
    window.show()
    sys.exit(app.exec_())
