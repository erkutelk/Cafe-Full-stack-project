try:
    from .detay import Ui_Form
except:
    from detay import Ui_Form
from PyQt5 import QtWidgets
import sys

class detay_page(QtWidgets.QWidget):
    def __init__(self,id_value,parent=None):
        super().__init__(parent)
        self.id_value=id_value
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.ui.lineEdit.setText(str(id_value))
    
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = detay_page(1)
    window.show()
    sys.exit(app.exec_())
