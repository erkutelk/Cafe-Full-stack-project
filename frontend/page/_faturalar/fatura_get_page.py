import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests

class FaturalarServis:
    def fatura(self, id):
        response = requests.get(f'http://127.0.0.1:8000/api/alinan-urun/fatura/{id}').json()
        return response


class Fatura(QtWidgets.QWidget):
    PENCERE_ISMI = "Fatura Detayı"
    FATURA_KDV = 0.20

    def __init__(self, item_id=None, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f'{self.PENCERE_ISMI} | {item_id}')
        self.resize(750, 800)
        self.setStyleSheet(self._get_style())

        self.main_layout = QtWidgets.QVBoxLayout(self)
        self.main_layout.setContentsMargins(25, 25, 25, 25)
        self.main_layout.setSpacing(20)

        servis = FaturalarServis()
        self.fatura_data = servis.fatura(item_id)

        self._create_header()
        self._create_info_card()
        self._create_product_table()
        self._create_summary_card()
        self._create_footer()

    def _create_header(self):
        header = QtWidgets.QLabel("Fatura Detayı")
        header.setObjectName("header")
        header.setAlignment(QtCore.Qt.AlignCenter)
        self.main_layout.addWidget(header)

    def _create_info_card(self):
        card = QtWidgets.QWidget()
        card.setObjectName("card")
        card.setProperty("class", "card")

        layout = QtWidgets.QHBoxLayout(card)

        fatura_id = QtWidgets.QLabel(f"Fatura No: {self.fatura_data['id']}")
        fatura_id.setStyleSheet("font-size:14px; font-weight:600; color:#2c3e50;")

        tarih = self.fatura_data['fatura_tarih'].split("T")[0]
        fatura_date = QtWidgets.QLabel(f"Tarih: {tarih}")
        fatura_date.setStyleSheet("font-size:14px; font-weight:600; color:#2c3e50;")

        layout.addWidget(fatura_id)
        layout.addStretch(1)
        layout.addWidget(fatura_date)

        self.main_layout.addWidget(card)

    def _create_product_table(self):
        card = QtWidgets.QWidget()
        card.setObjectName("card")
        card.setProperty("class", "card")

        layout = QtWidgets.QVBoxLayout(card)

        table = QtWidgets.QTableWidget()
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(["Ürün Adı", "Miktar", "Birim Fiyat", "Toplam"])
        table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)

        urunler = self.fatura_data["urunler"]
        table.setRowCount(len(urunler))

        for row, urun in enumerate(urunler):
            urun_adi = urun["urun_isim"]
            miktar = float(urun["miktar"])
            birim_fiyat = float(urun["birim_fiyat"])
            toplam = miktar * birim_fiyat

            table.setItem(row, 0, QtWidgets.QTableWidgetItem(urun_adi))
            table.setItem(row, 1, QtWidgets.QTableWidgetItem(f"{miktar:,.2f}"))
            table.setItem(row, 2, QtWidgets.QTableWidgetItem(f"{birim_fiyat:,.2f} ₺"))
            table.setItem(row, 3, QtWidgets.QTableWidgetItem(f"{toplam:,.2f} ₺"))

            for col in range(1, 4):
                table.item(row, col).setTextAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)

        layout.addWidget(table)
        self.main_layout.addWidget(card)

    def _create_summary_card(self):
        card = QtWidgets.QWidget()
        card.setObjectName("card")
        card.setProperty("class", "card")

        layout = QtWidgets.QVBoxLayout(card)
        layout.setAlignment(QtCore.Qt.AlignRight)

        toplam_tutar = self.fatura_data["toplam_tutar"]
        kdv_tutar = toplam_tutar * self.FATURA_KDV
        genel_toplam = toplam_tutar + kdv_tutar

        layout.addWidget(self._create_summary_row("Ara Toplam:", toplam_tutar))
        layout.addWidget(self._create_summary_row(f"KDV (%{self.FATURA_KDV*100:.0f}):", kdv_tutar))
        layout.addWidget(self._create_summary_row("Genel Toplam:", genel_toplam, is_total=True))

        self.main_layout.addWidget(card)

    def _create_summary_row(self, title, value, is_total=False):
        container = QtWidgets.QWidget()
        hlayout = QtWidgets.QHBoxLayout(container)
        hlayout.setContentsMargins(0, 0, 0, 0)

        title_label = QtWidgets.QLabel(title)
        title_label.setObjectName("summary_label")

        value_label = QtWidgets.QLabel(f"{value:,.2f} ₺")
        if is_total:
            value_label.setObjectName("total_value")
        else:
            value_label.setObjectName("summary_value")

        hlayout.addWidget(title_label)
        hlayout.addStretch(1)
        hlayout.addWidget(value_label)

        return container

    def _create_footer(self):
        footer = QtWidgets.QLabel("Bu fatura otomatik olarak oluşturulmuştur.")
        footer.setObjectName("footer")
        footer.setAlignment(QtCore.Qt.AlignCenter)
        self.main_layout.addWidget(footer)

    def _get_style(self):
        return """
            QWidget {
                background-color: #f9fafb;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            #header {
                font-size: 30px;
                font-weight: bold;
                color: #2c3e50;
            }
            .card {
                background-color: white;
                border-radius: 12px;
                padding: 20px;
                border: 1px solid #e0e0e0;
            }
            QTableWidget {
                border: none;
                font-size: 14px;
                gridline-color: #e0e0e0;
                selection-background-color: transparent;
            }
            QHeaderView::section {
                background-color: #f1f3f4;
                font-weight: bold;
                font-size: 13px;
                border: none;
                padding: 8px;
            }
            QTableWidget::item {
                padding: 8px;
            }
            #summary_label {
                font-size: 14px;
                color: #555;
            }
            #summary_value {
                font-size: 14px;
                font-weight: bold;
                color: #2c3e50;
            }
            #total_value {
                font-size: 18px;
                font-weight: bold;
                color: #e74c3c;
            }
            #footer {
                font-size: 12px;
                color: #777;
                background-color: #f1f1f1;
                border-radius: 8px;
                padding: 10px;
            }
        """


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = Fatura()
    window.show()
    sys.exit(app.exec_())
