from PyQt5 import QtGui
from PyQt5.QtGui import QColor, QPalette


APP_STYLE = """
* {
    font-family: "Segoe UI", "SF Pro Text", sans-serif;
}

QWidget {
    background-color: #F0EEE7;
    color: #252A2F;
    font-size: 14px;
}

QMainWindow, QDialog {
    background-color: #F0EEE7;
}

QLabel {
    background: transparent;
}

QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QDoubleSpinBox, QComboBox, QDateEdit {
    min-height: 42px;
    border: 1px solid #CBC7BC;
    border-radius: 7px;
    padding: 0 12px;
    background: #F9F8F3;
    color: #252A2F;
    selection-background-color: #DCE4F2;
    selection-color: #252A2F;
}

QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QSpinBox:focus,
QDoubleSpinBox:focus, QComboBox:focus, QDateEdit:focus {
    border: 2px solid #456C96;
    background: #FCFBF7;
}

QPushButton {
    min-height: 42px;
    border: 1px solid #CCC8BD;
    border-radius: 7px;
    padding: 8px 14px;
    background: #F8F7F2;
    color: #2E3337;
    font-weight: 600;
}

QPushButton:hover {
    background: #E7E5DE;
    border-color: #B9B5AA;
}

QPushButton:pressed {
    background: #DDDAD1;
}

QPushButton:disabled {
    background: #E8E6DF;
    color: #9A9993;
}

QTableWidget, QTableView {
    background: #F9F8F3;
    alternate-background-color: #F1EFE8;
    border: 1px solid #D8D5CA;
    border-radius: 8px;
    gridline-color: #DEDCD3;
    selection-background-color: #CEDAF0;
    selection-color: #252A2F;
}

QHeaderView::section {
    background: #E8E6DE;
    color: #5F625F;
    border: none;
    border-right: 1px solid #D8D5CA;
    border-bottom: 1px solid #D0CDBC;
    padding: 11px 9px;
    font-weight: 700;
}

QTableWidget::item, QTableView::item {
    padding: 9px 8px;
    border-bottom: 1px solid #E2DFD5;
}

QFrame {
    border: none;
}

QGroupBox {
    border: 1px solid #D8D5CA;
    border-radius: 8px;
    margin-top: 12px;
    padding: 16px;
    background: #F8F7F2;
}

QTabWidget::pane {
    border: 1px solid #D8D5CA;
    border-radius: 8px;
    background: #F9F8F3;
}

QTabBar::tab {
    background: #E8E6DE;
    color: #686B68;
    border: none;
    border-radius: 6px 6px 0 0;
    padding: 10px 16px;
    margin-right: 3px;
}

QTabBar::tab:selected {
    background: #F9F8F3;
    color: #456C96;
    font-weight: 700;
}

QScrollArea, QScrollArea > QWidget > QWidget {
    border: none;
    background: transparent;
}

QScrollBar:vertical {
    width: 9px;
    background: transparent;
}

QScrollBar::handle:vertical {
    background: #BCB8AC;
    border-radius: 4px;
    min-height: 28px;
}

QScrollBar:horizontal {
    height: 9px;
    background: transparent;
}

QScrollBar::handle:horizontal {
    background: #BCB8AC;
    border-radius: 4px;
    min-width: 28px;
}

QCheckBox {
    spacing: 8px;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border: 1px solid #AAA79D;
    border-radius: 4px;
    background: #F9F8F3;
}

QCheckBox::indicator:checked {
    background: #456C96;
    border-color: #456C96;
}

QMessageBox {
    background: #F9F8F3;
}
"""


def apply_application_theme(app):
    app.setStyle("Fusion")
    app.setFont(QtGui.QFont("Segoe UI", 10))
    palette = app.palette()
    palette.setColor(QPalette.Window, QColor("#F0EEE7"))
    palette.setColor(QPalette.WindowText, QColor("#252A2F"))
    palette.setColor(QPalette.Base, QColor("#F9F8F3"))
    palette.setColor(QPalette.AlternateBase, QColor("#F1EFE8"))
    palette.setColor(QPalette.Text, QColor("#252A2F"))
    palette.setColor(QPalette.Button, QColor("#F8F7F2"))
    palette.setColor(QPalette.ButtonText, QColor("#2E3337"))
    palette.setColor(QPalette.Highlight, QColor("#456C96"))
    palette.setColor(QPalette.HighlightedText, QColor("#FFFFFF"))
    app.setPalette(palette)
    app.setStyleSheet(APP_STYLE)
