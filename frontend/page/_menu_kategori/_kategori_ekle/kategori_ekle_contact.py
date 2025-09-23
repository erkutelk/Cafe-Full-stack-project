try:
    from kategori_ekle import Ui_Form
except:
    from .kategori_ekle import Ui_Form


from PyQt5 import QtWidgets
import sys

class MenuKategoriIletisim(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
  


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MenuKategoriIletisim()
    window.show()
    sys.exit(app.exec_())
