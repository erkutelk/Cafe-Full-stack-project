import requests
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QMessageBox

API_URL = "http://127.0.0.1:8000/users/all/"

def get_all_users(token):
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(API_URL, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        QMessageBox.warning(None, "Hata", f"Kullanıcı listesi alınamadı: {response.status_code}")
        return []

class AdminUserList(QWidget):
    def __init__(self, token):
        super().__init__()
        self.token = token
        self.setWindowTitle("Tüm Kullanıcılar (Admin)")

        # Layout'u widget ile ilişkilendiriyoruz
        layout = QVBoxLayout(self)

        self.table = QTableWidget()
        layout.addWidget(self.table)

        self.load_users()

    def load_users(self):
        users = get_all_users(self.token)
        self.table.setRowCount(len(users))
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "User Name", "Email", "Role"])

        for row, user in enumerate(users):
            self.table.setItem(row, 0, QTableWidgetItem(str(user['id'])))
            self.table.setItem(row, 1, QTableWidgetItem(user['username']))
            self.table.setItem(row, 2, QTableWidgetItem(user['email']))
            self.table.setItem(row, 3, QTableWidgetItem(user['role']))
