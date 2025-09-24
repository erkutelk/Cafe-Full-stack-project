# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Form(object):
    def __init__(self, id):
        self.id = id

    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.setWindowModality(QtCore.Qt.NonModal)
        Form.resize(474, 400)
        Form.setStyleSheet("background-color: #f6f6f6;")

        # Üstteki başlık alanı
        self.widget = QtWidgets.QWidget(Form)
        self.widget.setGeometry(QtCore.QRect(11, 11, 451, 71))
        self.widget.setStyleSheet("border-radius:15px;\n"
                                  "background-color: rgb(229, 229, 229);")
        self.widget.setObjectName("widget")
        self.label = QtWidgets.QLabel(self.widget)
        self.label.setGeometry(QtCore.QRect(10, 20, 181, 31))
        font = QtGui.QFont()
        font.setFamily("Raleway Black")
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setObjectName("label")

        self.pushButton = QtWidgets.QPushButton(Form)
        self.pushButton.setGeometry(QtCore.QRect(11, 361, 451, 28))
        self.pushButton.setStyleSheet("background-color: rgb(234, 242, 5);")
        self.pushButton.setObjectName("pushButton")

        self.pushButton_2 = QtWidgets.QPushButton(Form)
        self.pushButton_2.setGeometry(QtCore.QRect(11, 326, 451, 28))
        self.pushButton_2.setStyleSheet("background-color: rgb(234, 242, 5);")
        self.pushButton_2.setObjectName("pushButton_2")

        self.widget_2 = QtWidgets.QWidget(Form)
        self.widget_2.setGeometry(QtCore.QRect(11, 98, 448, 211))
        self.widget_2.setStyleSheet("border-radius:10px;\n"
                                    "background-color: rgb(229, 229, 229);")
        self.widget_2.setObjectName("widget_2")

        self.label_2 = QtWidgets.QLabel(self.widget_2)
        self.label_2.setGeometry(QtCore.QRect(11, 28, 30, 16))
        font = QtGui.QFont()
        font.setPointSize(8)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")

        self.lineEdit = QtWidgets.QLineEdit(self.widget_2)
        self.lineEdit.setGeometry(QtCore.QRect(80, 28, 361, 31))
        self.lineEdit.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit.setObjectName("lineEdit")

        self.label_3 = QtWidgets.QLabel(self.widget_2)
        self.label_3.setGeometry(QtCore.QRect(11, 80, 60, 16))
        font = QtGui.QFont()
        font.setPointSize(8)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")

        self.lineEdit_2 = QtWidgets.QLineEdit(self.widget_2)
        self.lineEdit_2.setGeometry(QtCore.QRect(80, 70, 361, 31))
        self.lineEdit_2.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_2.setObjectName("lineEdit_2")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.label.setText(_translate("Form", "Tedarikçi Bilgileri"))
        self.pushButton.setText(_translate("Form", "Kaydet"))
        self.pushButton_2.setText(_translate("Form", "Sil"))
        self.label_3.setText(_translate("Form", "Tedarikçi"))
        self.label_2.setText(_translate("Form", "ID"))


class DetayPenceresi(QtWidgets.QWidget):
    def __init__(self, id_, parent=None):
        super().__init__(parent)
        self.id = id_
        self.ui = Ui_Form(id=self.id)
        self.ui.setupUi(self)

        self.servis = TedarikciDetayServis()
        response_api = self.servis.tedarikci(self.id)

        id_value = response_api['id']
        satici_ismi = response_api['Satici_ismi']

        self.ui.lineEdit.setText(str(id_value))
        self.ui.lineEdit_2.setText(satici_ismi)

        self.ui.pushButton.clicked.connect(self.kaydet)
        self.ui.pushButton_2.clicked.connect(self.sil)

    def kaydet(self):
        print(f"{self.id} kaydedildi")

    def sil(self):
        print(f"{self.id} silindi")


class TedarikciDetayServis:
    def tedarikci(self, id):
        import requests
        url = f'http://127.0.0.1:8000/api/alinan-urun/tedarikci/{id}'
        response = requests.get(url=url)
        return response.json()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form = DetayPenceresi(id_=1)
    Form.show()
    sys.exit(app.exec_())
