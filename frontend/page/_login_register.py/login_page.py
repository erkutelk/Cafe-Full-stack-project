import sys
import requests
import keyring
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QMessageBox
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))  # frontend klasörü

from app import MyApp

API_BASE = "http://127.0.0.1:8000"
APP_NAME = "CafeYonetimApp"

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cafe Yönetim - Giriş")
        self.resize(300, 150)

        self.username = QLineEdit(self)
        self.username.setPlaceholderText("Kullanıcı Adı")

        self.password = QLineEdit(self)
        self.password.setPlaceholderText("Şifre")
        self.password.setEchoMode(QLineEdit.Password)

        self.login_button = QPushButton("Giriş Yap")
        self.login_button.clicked.connect(self.login)

        layout = QVBoxLayout()
        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(self.login_button)
        self.setLayout(layout)

    def login(self):
        data = {"username": self.username.text(), "password": self.password.text()}
        headers = {"Content-Type": "application/json"}
        try:
            response = requests.post(f"{API_BASE}/users/login/", json=data, headers=headers)
            if response.status_code == 200:
                tokens = response.json()
                keyring.set_password(APP_NAME, "access_token", tokens['access'])
                keyring.set_password(APP_NAME, "refresh_token", tokens['refresh'])

                QMessageBox.information(self, "Başarılı", "Giriş Başarılı!")
                # Başarılı giriş sonrası ana uygulamayı başlat
                self.start_main_app()
                
            else:
                QMessageBox.warning(self, "Hata", f"Kullanıcı adı veya şifre yanlış!\n{response.text}")
        except requests.exceptions.ConnectionError:
            QMessageBox.critical(self, "Sunucu Hatası", "API'ye bağlanılamadı. Sunucu çalışıyor mu?")

    def start_main_app(self):
        self.main_app = MyApp()
        self.main_app.show()
        self.close()  # Login penceresini kapat

if __name__ == "__main__":
    app = QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.show()
    sys.exit(app.exec_())
