
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from kullanici_giris import Ui_Form

from PyQt5 import QtWidgets
import sys
from PyQt5 import QtWidgets, QtCore
import requests
import os
import sys
import requests
import keyring
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, 
                            QMessageBox, QLabel, QFrame, QSizePolicy, QHBoxLayout)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIcon, QPixmap
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))) 
from app import MyApp

API_BASE = "http://127.0.0.1:8000"
APP_NAME = "CafeYonetimApp"
class TedarikciEklePage(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.login)

    def input_text_degerleri(self):
        user_name=self.ui.lineEdit.text()
        password=self.ui.lineEdit_2.text()
        return {'user_name':user_name,
                'password':password}
    


    def login(self):
        data = {"username": self.ui.lineEdit.text(), "password": self.ui.lineEdit_2.text()}
        headers = {"Content-Type": "application/json"}
        try:
            response = requests.post(f"{API_BASE}/users/login/", json=data, headers=headers)
            if response.status_code == 200:
                tokens = response.json()
                keyring.set_password(APP_NAME, "access_token", tokens['access'])
                keyring.set_password(APP_NAME, "refresh_token", tokens['refresh'])
                self.fetch_user_info(tokens['access'])
                QMessageBox.information(self, "Başarılı", "Giriş Başarılı!")
                self.start_main_app()
            else:
                QMessageBox.warning(self, "Hata", f"Kullanıcı adı veya şifre yanlış!\n{response.text}")
        except requests.exceptions.ConnectionError:
            QMessageBox.critical(self, "Sunucu Hatası", "API'ye bağlanılamadı. Sunucu çalışıyor mu?")

    def fetch_user_info(self, access_token):
        headers = {"Authorization": f"Bearer {access_token}"}
        response = requests.get(f"{API_BASE}/users/me/", headers=headers)
        if response.status_code == 200:
            self.current_user = response.json()
            print("Giriş yapan kullanıcı:", self.current_user)
        else:
            QMessageBox.warning(self, "Hata", "Kullanıcı bilgileri alınamadı!")

    def start_main_app(self):
        self.main_app = MyApp(user=self.current_user)
        self.main_app.show()
        self.close()



if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = TedarikciEklePage()
    window.show()
    sys.exit(app.exec_())
