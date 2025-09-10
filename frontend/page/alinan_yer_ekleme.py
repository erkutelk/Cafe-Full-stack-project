from PyQt5 import QtWidgets, QtGui, QtCore
import requests
import sys

class AlinanYerEkle(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Satıcı Ekleme Uygulaması")
        self.setFixedSize(400, 250)
        
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(20)

        self.setStyleSheet("""
            QWidget {
                background-color: #f0f2f5;
                font-family: 'Segoe UI', 'Roboto', sans-serif;
            }
            QLabel#titleLabel {
                font-size: 24px;
                font-weight: bold;
                color: #333;
                margin-bottom: 10px;
            }
            QLineEdit {
                border: 1px solid #ccc;
                border-radius: 8px;
                padding: 12px;
                font-size: 16px;
                background-color: #fff;
            }
            QPushButton {
                border: none;
                border-radius: 8px;
                padding: 12px 20px;
                font-size: 16px;
                font-weight: bold;
            }
            #kaydet_btn {
                background-color: #4a90e2;
                color: white;
            }
            #kaydet_btn:hover {
                background-color: #5cacee;
            }
            #iptal_btn {
                background-color: #e0e0e0;
                color: #888;
            }
            #iptal_btn:hover {
                background-color: #d0d0d0;
            }
            QMessageBox {
                font-family: 'Segoe UI', sans-serif;
            }
        """)

        self.setup_ui(main_layout)

    def setup_ui(self, layout):
        title_label = QtWidgets.QLabel("Yeni Satıcı Ekle", self)
        title_label.setObjectName("titleLabel")
        layout.addWidget(title_label, alignment=QtCore.Qt.AlignmentFlag.AlignCenter)
        
        self.alinan_yer = QtWidgets.QLineEdit(self)
        self.alinan_yer.setPlaceholderText("Satıcı adını giriniz...")
        layout.addWidget(self.alinan_yer)

        button_layout = QtWidgets.QHBoxLayout()
        button_layout.setSpacing(10)

        self.kaydet_btn = QtWidgets.QPushButton('Kaydet')
        self.kaydet_btn.setObjectName("kaydet_btn")
        self.kaydet_btn.clicked.connect(self.kaydet)
        
        self.iptal_btn = QtWidgets.QPushButton('İptal')
        self.iptal_btn.setObjectName("iptal_btn")
        self.iptal_btn.clicked.connect(self.iptal)
        
        button_layout.addWidget(self.kaydet_btn)
        button_layout.addWidget(self.iptal_btn)

        layout.addLayout(button_layout)
        layout.addStretch()

    def kaydet(self):
        satici_adi = self.alinan_yer.text().strip()
        if not satici_adi:
            QtWidgets.QMessageBox.warning(self, "Uyarı", "Lütfen bir satıcı adı girin.")
            return

        servis = AlinanYerServis()
        try:
            response = servis.ekle(satici_adi)
            if response.status_code == 200:
                QtWidgets.QMessageBox.information(self, "Başarılı", "Satıcı başarıyla eklendi!")
                self.alinan_yer.clear()
            else:
                QtWidgets.QMessageBox.warning(self, "Hata", f"Satıcı eklenemedi! ({response.status_code})")
        except requests.exceptions.RequestException as e:
            QtWidgets.QMessageBox.critical(self, "Bağlantı Hatası", f"Sunucuya bağlanılamadı: {e}")
    
    def iptal(self):
        self.close()

class AlinanYerServis:
    def ekle(self, text):
        url = 'http://127.0.0.1:8000/api/alinan-urun/create'
        data = {'Satici_ismi': text}
        response = requests.post(url=url, data=data, timeout=5)
        return response

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = AlinanYerEkle()
    window.show()
    sys.exit(app.exec_())