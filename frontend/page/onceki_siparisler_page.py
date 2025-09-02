import sys
import requests
from PyQt5 import QtWidgets, QtCore

API_URL = "http://127.0.0.1:8000/api/siparis-olusturma/tamamlanan-siparisler"

class OncekiSiparisler(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Önceki Siparişler")
        self.setGeometry(120, 80, 1300, 750)

        # === ANA YAPI ===
        self.central = QtWidgets.QWidget()
        self.setCentralWidget(self.central)
        self.layout = QtWidgets.QHBoxLayout(self.central)
        self.layout.setContentsMargins(0,0,0,0)
        self.layout.setSpacing(0)

        self.orders = []  # API’den gelecek siparişler

        self.initUI()
        self.fetchOrders()

    # === UI KURULUM ===
    def initUI(self):
        self.setStyleSheet("""
            QMainWindow { background: #f5f7fa; }
            QWidget { font-family: 'Segoe UI'; color: #2c3e50; }
            QLabel#title { font-size: 22px; font-weight: 700; margin: 15px; }
            QLabel#count { font-size: 14px; color: #636e72; margin: 0 15px; }
            QLineEdit {
                border: 1.5px solid #dcdde1;
                border-radius: 16px;
                padding: 10px 14px;
                margin: 10px 15px;
                font-size: 14px;
                background: #fff;
            }
            QListWidget { border: none; background: transparent; }
            QListWidget::item {
                background: #fff;
                border: 1px solid #e6ecf1;
                border-radius: 12px;
                margin: 6px 10px;
                padding: 14px;
                font-size: 14px;
            }
            QListWidget::item:hover { background: #f1f9ff; border: 1px solid #74b9ff; }
            QListWidget::item:selected {
                background: #dfefff;
                border: 2px solid #0984e3;
                font-weight: bold;
            }
            QTextBrowser {
                background: #fff;
                border-radius: 12px;
                padding: 24px;
                border: none;
                font-size: 14px;
            }
        """)

        # === SOL PANEL (Liste) ===
        self.left_panel = QtWidgets.QWidget()
        self.left_layout = QtWidgets.QVBoxLayout(self.left_panel)

        self.title = QtWidgets.QLabel("Tamamlanan Siparişler")
        self.title.setObjectName("title")

        self.search = QtWidgets.QLineEdit()
        self.search.setPlaceholderText("🔍 Ara...")

        self.count_label = QtWidgets.QLabel("")
        self.count_label.setObjectName("count")

        self.listWidget = QtWidgets.QListWidget()

        self.left_layout.addWidget(self.title)
        self.left_layout.addWidget(self.search)
        self.left_layout.addWidget(self.count_label)
        self.left_layout.addWidget(self.listWidget)

        self.layout.addWidget(self.left_panel, 2)

        # === SAĞ PANEL (Detaylar) ===
        self.right_panel = QtWidgets.QWidget()
        self.right_layout = QtWidgets.QVBoxLayout(self.right_panel)

        self.detail_title = QtWidgets.QLabel("Sipariş Detayları")
        self.detail_title.setObjectName("title")

        self.detail_text = QtWidgets.QTextBrowser()

        self.right_layout.addWidget(self.detail_title)
        self.right_layout.addWidget(self.detail_text)

        self.layout.addWidget(self.right_panel, 3)

        # === Signal bağlama ===
        self.search.textChanged.connect(self.filterOrders)
        self.listWidget.itemSelectionChanged.connect(self.showDetails)

    # === API’DEN VERİ AL ===
    def fetchOrders(self):
        try:
            res = requests.get(API_URL, timeout=5)
            print(res.json()[0])
            res.raise_for_status()
            self.orders = res.json()
            self.populateList()
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Hata", f"API bağlantısı başarısız:\n{e}")

    # === SOL TARAFA EKLE ===
    def populateList(self):
        self.listWidget.clear()
        for order in self.orders:
            oid = str(order.get("id", ""))
            masa = str(order.get("masa", {}).get("masaNumarası", ""))
            tarih = QtCore.QDateTime.fromString(order.get("tarih"), QtCore.Qt.ISODate).toString("dd.MM.yyyy hh:mm")
            text = f"#{oid} | Masa {masa} | {tarih}"
            item = QtWidgets.QListWidgetItem(text)
            item.setData(QtCore.Qt.UserRole, order)
            self.listWidget.addItem(item)
        self.count_label.setText(f"Toplam Sipariş: {len(self.orders)}")

    # === ARAMA ===
    def filterOrders(self):
        q = self.search.text().lower()
        visible = 0
        for i in range(self.listWidget.count()):
            item = self.listWidget.item(i)
            data = item.data(QtCore.Qt.UserRole)
            oid = str(data.get("id", "")).lower()
            masa = str(data.get("masa", {}).get("masaNumarası", "")).lower()
            tarih = QtCore.QDateTime.fromString(data.get("tarih"), QtCore.Qt.ISODate).toString("dd.MM.yyyy hh:mm").lower()

            if q in oid or q in masa or q in tarih:
                item.setHidden(False)
                visible += 1
            else:
                item.setHidden(True)
        self.count_label.setText(f"Görüntülenen: {visible}")

    # === DETAY PANELİ ===
    def showDetails(self):
        item = self.listWidget.currentItem()
        if not item:
            self.detail_text.setHtml("<p style='color:#636e72;'>Bir sipariş seçiniz.</p>")
            return

        order = item.data(QtCore.Qt.UserRole)
        oid = order.get("id", "")
        masa = order.get("masa", {}).get("masaNumarası", "")
        tarih = QtCore.QDateTime.fromString(order.get("tarih"), QtCore.Qt.ISODate).toString("dd.MM.yyyy hh:mm")

        subtotal = 0.0
        html = f"""
        <h2 style="text-align:center; margin-bottom:10px;">SİPARİŞ MAKBUZU</h2>
        <hr>
        <p><b>No:</b> #{oid} &nbsp; | &nbsp; <b>Masa:</b> {masa} &nbsp; | &nbsp; <b>Tarih:</b> {tarih}</p>
        <table width="100%" style="border-collapse:collapse; margin-top:10px;" border="0">
        <tr style="background:#f1f9ff; font-weight:bold;">
            <td>Ürün</td><td align="center">Adet</td><td align="right">Birim</td><td align="right">Toplam</td>
        </tr>
        """
        for k in order.get("kalemler", []):
            isim = k.get("urun", {}).get("isim", "")
            fiyat = float(k.get("urun", {}).get("fiyat", 0))
            adet = k.get("adet", 0)
            notlar = k.get("notlar", "")
            toplam = fiyat * adet
            subtotal += toplam
            html += f"""
            <tr>
                <td>{isim}</td>
                <td align="center">{adet}</td>
                <td align="right">₺{fiyat:.2f}</td>
                <td align="right">₺{toplam:.2f}</td>
            </tr>
            """
            if notlar:
                html += f"<tr><td colspan='4' style='font-size:12px; color:#636e72;'>Not: {notlar}</td></tr>"

        html += f"""
        </table>
        <hr>
        <h3 style="text-align:right;">Toplam: ₺{subtotal:.2f}</h3>
        """
        self.detail_text.setHtml(html)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    win = OncekiSiparisler()
    win.show()
    sys.exit(app.exec_())
