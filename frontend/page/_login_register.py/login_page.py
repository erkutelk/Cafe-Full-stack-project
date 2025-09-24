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

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cafe Yönetim - Giriş")
        self.setFixedSize(800, 500)
        self.setStyleSheet("background-color: #f5f7fa; font-family: 'Arial', sans-serif;")

        # Ana layout: Yan yana iki bölüm için
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Sol Panel: Görsel ve Marka Kimliği
        left_panel = QFrame(self)
        left_panel.setMinimumWidth(300)
        left_panel.setStyleSheet("""
            QFrame {
                background-color: #34495e;
                border-top-left-radius: 15px;
                border-bottom-left-radius: 15px;
                color: white;
            }
        """)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setAlignment(Qt.AlignCenter)
        
        logo_label = QLabel(self)

        
        logo_label.setText("CAFEE YONETIM")
        slogan=QLabel('  ☕Dijitalleşen Cafe Yönetimi')
        logo_label.setFont(QFont("Arial", 12, QFont.Bold))
        logo_label.setAlignment(Qt.AlignCenter)
        
        left_layout.addWidget(logo_label)
        left_layout.addWidget(slogan)

        # Sağ Panel: Giriş Formu
        right_panel = QFrame(self)
        right_panel.setMinimumWidth(500)
        right_panel.setStyleSheet("""
            QFrame {
                background-color: white;
                border-top-right-radius: 15px;
                border-bottom-right-radius: 15px;
            }
        """)
        right_layout = QVBoxLayout(right_panel)
        right_layout.setAlignment(Qt.AlignCenter)
        right_layout.setSpacing(25)

        welcome_label = QLabel("Hoş Geldiniz", self)
        welcome_label.setFont(QFont("Arial", 24, QFont.Bold))
        welcome_label.setStyleSheet("color: #2c3e50;")
        right_layout.addWidget(welcome_label, alignment=Qt.AlignCenter)

        sub_label = QLabel("Lütfen giriş yaparak devam edin.", self)
        sub_label.setFont(QFont("Arial", 12))
        sub_label.setStyleSheet("color: #7f8c8d; margin-bottom: 20px;")
        right_layout.addWidget(sub_label, alignment=Qt.AlignCenter)

        self.username_input = QLineEdit(self)
        self.username_input.setPlaceholderText("Kullanıcı Adı")
        self.username_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #bdc3c7;
                border-radius: 8px;
                padding: 12px;
                font-size: 16px;
                color: #34495e;
            }
            QLineEdit:focus {
                border: 2px solid #3498db;
            }
        """)
        self.username_input.setFixedSize(300, 45)
        right_layout.addWidget(self.username_input, alignment=Qt.AlignCenter)

        self.password_input = QLineEdit(self)
        self.password_input.setPlaceholderText("Şifre")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #bdc3c7;
                border-radius: 8px;
                padding: 12px;
                font-size: 16px;
                color: #34495e;
            }
            QLineEdit:focus {
                border: 2px solid #3498db;
            }
        """)
        self.password_input.setFixedSize(300, 45)
        right_layout.addWidget(self.password_input, alignment=Qt.AlignCenter)
        
        self.login_button = QPushButton("Giriş Yap")
        self.login_button.setFont(QFont("Arial", 14, QFont.Bold))
        self.login_button.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border-radius: 8px;
                padding: 12px;
                border: none;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #2471a3;
            }
        """)
        self.login_button.setFixedSize(300, 50)
        self.login_button.clicked.connect(self.login)
        right_layout.addWidget(self.login_button, alignment=Qt.AlignCenter)

        main_layout.addWidget(left_panel)
        main_layout.addWidget(right_panel)

        self.current_user = None

    def login(self):
        data = {"username": self.username_input.text(), "password": self.password_input.text()}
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

if __name__ == "__main__":
    app = QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.show()
    sys.exit(app.exec_())