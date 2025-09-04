import sys
import os
from PyQt5 import QtWidgets, QtCore, QtGui
import requests
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt

# API sabitleri
MASA_API = "http://127.0.0.1:8000/api/siparis-olusturma/masa-list/"
URUN_API = "http://127.0.0.1:8000/api/list/"
SIPARIS_KALEMI_API = "http://127.0.0.1:8000/api/siparis-olusturma/siparis-kalemi/create"
SIPARIS_GET = 'http://127.0.0.1:8000/api/siparis-olusturma/siparis/'
SIPARIS_OLUSTUR_URL = 'http://127.0.0.1:8000/api/siparis-olusturma/siparis-olustur/siparis-create'

# Statik resim klasörü: BURAYI KESİNLİKLE KONTROL EDİN VE DOĞRU YOLU VERİN
# API'den gelen resim yolları genellikle 'media/menu_resimleri/resim_adi.jpg' şeklinde olur.
# Bu durumda IMAGE_BASE_PATH'in doğrudan 'menu_resimleri' klasörünü işaret etmesi gerekir.
IMAGE_BASE_PATH = r"C:\Users\erkut\Cafe-Projects\api\menu_resimleri"


class ElevationFrame(QtWidgets.QFrame):
    """Gölge efekti için çerçeve."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QtWidgets.QFrame.NoFrame)
        self.setAttribute(QtCore.Qt.WA_StyledBackground, True)
        self.setProperty("elev", "1")


class PillButton(QtWidgets.QPushButton):
    """Kategori seçiminde kullanılan chip/pill buton."""

    def __init__(self, text, checkable=True, parent=None):
        super().__init__(text, parent)
        self.setCheckable(checkable)
        self.setCursor(QtCore.Qt.PointingHandCursor)
        self.setMinimumHeight(32)
        self.setProperty("variant", "pill")


class LoadingOverlay(QtWidgets.QWidget):
    """Yükleniyor animasyonu için saydam katman."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(QtCore.Qt.WA_NoSystemBackground)
        self.setAttribute(QtCore.Qt.WA_TransparentForMouseEvents)
        self.spinner = QtWidgets.QLabel("Yükleniyor...", self)
        self.spinner.setAlignment(QtCore.Qt.AlignCenter)
        self.spinner.setStyleSheet("font-weight:600; font-size:14px;")
        self.hide()

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self.spinner.resize(self.size())

    def start(self):
        self.setStyleSheet("background: rgba(0,0,0,0.05);")
        self.show()
        self.raise_()

    def stop(self):
        self.hide()


class OrderItemWidget(QtWidgets.QWidget):
    """Sipariş özet tablosu için custom widget."""

    def __init__(self, item_data, parent=None):
        super().__init__(parent)
        self.data = item_data
        layout = QtWidgets.QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        # Ürün resmi
        self.image_label = QtWidgets.QLabel()
        self.image_label.setFixedSize(50, 50)
        self.image_label.setAlignment(Qt.AlignCenter)
        self._load_image(self.data.get('menu', {}).get('resim'))

        # Ürün adı ve fiyatı
        info_layout = QtWidgets.QVBoxLayout()
        info_layout.setSpacing(2)
        name_label = QtWidgets.QLabel(self.data.get('menu', {}).get('isim', 'Ürün'))
        price_label = QtWidgets.QLabel(f"₺{self.data.get('menu', {}).get('fiyat', 0):.2f}")
        price_label.setStyleSheet("color: #6b7280; font-size: 12px;")
        info_layout.addWidget(name_label)
        info_layout.addWidget(price_label)
        info_layout.addStretch()

        layout.addWidget(self.image_label)
        layout.addLayout(info_layout)
        layout.addStretch()

    def _load_image(self, resim_path):
        if not resim_path:
            self.image_label.setText("Resim Yok")
            return
        
        # API'den gelen yoldan sadece dosya adını al (ör: 'kahve.jpg')
        image_filename = os.path.basename(resim_path)
        full_path = os.path.join(IMAGE_BASE_PATH, image_filename)
        
        if os.path.exists(full_path):
            pixmap = QPixmap(full_path)
            if not pixmap.isNull():
                self.image_label.setPixmap(pixmap.scaled(50, 50, Qt.KeepAspectRatio, Qt.SmoothTransformation))
            else:
                self.image_label.setText("Resim Hatalı")
        else:
            self.image_label.setText("Resim Yok")


class MasaSiparis(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cafe Sipariş Ekranı — Modern")
        self.resize(1280, 760)
        self.setWindowIcon(self._app_icon())

        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})
        self.timeout = 8  # saniye

        self.selected_table = None
        self.order_items = {}  # {urun_id: {menu: {...}, qty: int}}
        self.MENU = []
        self.CATEGORIES = []

        # === KÖK ===
        root = QtWidgets.QWidget()
        self.setCentralWidget(root)
        root_layout = QtWidgets.QVBoxLayout(root)
        root_layout.setContentsMargins(12, 12, 12, 12)
        root_layout.setSpacing(12)

        # Üst App Bar
        root_layout.addWidget(self._build_appbar())

        # Ana içerik
        content = QtWidgets.QSplitter()
        content.setHandleWidth(10)
        content.setChildrenCollapsible(False)
        content.addWidget(self._build_left_tables())
        content.addWidget(self._build_center_menu())
        content.addWidget(self._build_right_order())
        content.setStretchFactor(0, 1)
        content.setStretchFactor(1, 2)
        content.setStretchFactor(2, 2)
        root_layout.addWidget(content, 1)

        # Yükleniyor overlay (tüm ekran)
        self.overlay = LoadingOverlay(root)

        # Veri çekimleri
        self.load_products()
        self.load_masa_api()
        self.refresh_menu_list()

        # Tema
        self.apply_styles()

        # Status bar
        self.statusBar().showMessage("Hazır")

    # ========== UI Bileşenleri ==========

    def _build_appbar(self):
        bar = ElevationFrame()
        bar.setProperty("elev", "2")
        layout = QtWidgets.QHBoxLayout(bar)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(8)
        title = QtWidgets.QLabel("☕  Cafe Sipariş")
        title.setStyleSheet('background-color:none;')
        title.setObjectName("AppTitle")
        layout.addWidget(title)
        layout.addStretch()

        refresh_btn = QtWidgets.QPushButton("Yenile")
        refresh_btn.clicked.connect(self._refresh_all)
        layout.addWidget(refresh_btn)

        theme_btn = QtWidgets.QPushButton("Aydınlık/Koyu")
        theme_btn.clicked.connect(self._toggle_theme)
        layout.addWidget(theme_btn)

        return bar

    def _build_left_tables(self):
        wrap = ElevationFrame()
        wrap.setStyleSheet('border:0px;')
        wrap.setMinimumWidth(280)
        v = QtWidgets.QVBoxLayout(wrap)
        v.setContentsMargins(12, 12, 12, 12)
        v.setSpacing(10)

        header = QtWidgets.QHBoxLayout()
        lbl = QtWidgets.QLabel("Masalar")
        lbl.setStyleSheet('background-color:none;')
        lbl.setObjectName("SectionTitle")
        header.addWidget(lbl)
        header.addStretch()
        self.table_search = QtWidgets.QLineEdit()
        self.table_search.setPlaceholderText("Masa ara...")
        self.table_search.setStyleSheet('background-color:#737373;')
        self.table_search.textChanged.connect(self._filter_tables)
        self.table_search.setClearButtonEnabled(True)
        header.addWidget(self.table_search)
        v.addLayout(header)

        self.tables_scroll = QtWidgets.QScrollArea()
        self.tables_scroll.setWidgetResizable(True)
        # Sadece bu satırı ekliyoruz:
        self.tables_scroll.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff) 
        
        holder = QtWidgets.QWidget()
        self.table_grid = QtWidgets.QGridLayout(holder)
        self.table_grid.setContentsMargins(4, 4, 4, 4)
        self.table_grid.setHorizontalSpacing(8)
        self.table_grid.setVerticalSpacing(8)
        self.tables_scroll.setWidget(holder)
        v.addWidget(self.tables_scroll, 1)
        return wrap

    def _build_center_menu(self):
        wrap = ElevationFrame()
        v = QtWidgets.QVBoxLayout(wrap)
        v.setContentsMargins(12, 12, 12, 12)
        v.setSpacing(10)

        # Filtre paneli
        filters = QtWidgets.QHBoxLayout()
        self.search = QtWidgets.QLineEdit()
        self.search.setPlaceholderText("Ürün ara...")
        self.search.textChanged.connect(self.refresh_menu_list)
        self.search.setClearButtonEnabled(True)
        filters.addWidget(self.search, 2)

        self.category_area = QtWidgets.QScrollArea()
        self.category_area.setStyleSheet("border: 0px; background: #93D929; border-radius:12px;")
        

        self.category_area.setWidgetResizable(True)
        self.category_area.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.category_wrap = QtWidgets.QWidget()
        self.category_flow = QtWidgets.QHBoxLayout(self.category_wrap)
        self.category_flow.setContentsMargins(0, 0, 0, 0)
        self.category_flow.setSpacing(8)
        self.category_area.setWidget(self.category_wrap)
        filters.addWidget(self.category_area, 3)
        v.addLayout(filters)

        # Menü listesi (resimli)
        self.menu_list = QtWidgets.QListWidget()
        self.menu_list.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.menu_list.itemDoubleClicked.connect(self.add_selected_menu_item)
        self.menu_list.setSpacing(6)
        self.menu_list.setIconSize(QtCore.QSize(64, 64))
        v.addWidget(self.menu_list, 1)

        # Hızlı ekleme
        quick = QtWidgets.QHBoxLayout()
        quick.addWidget(QtWidgets.QLabel("Adet"))
        self.qty_spin = QtWidgets.QSpinBox()
        self.qty_spin.setMinimum(1)
        self.qty_spin.setMaximum(99)
        quick.addWidget(self.qty_spin)
        add_btn = QtWidgets.QPushButton("Sepete Ekle")
        add_btn.clicked.connect(self.add_selected_menu_item)
        quick.addStretch()
        quick.addWidget(add_btn)
        v.addLayout(quick)
        return wrap

    def _build_right_order(self):
        wrap = ElevationFrame()
        v = QtWidgets.QVBoxLayout(wrap)
        v.setContentsMargins(12, 12, 12, 12)
        v.setSpacing(10)

        top = QtWidgets.QHBoxLayout()
        lbl = QtWidgets.QLabel("Sipariş Özeti")
        lbl.setStyleSheet('background-color:none;')
        lbl.setObjectName("SectionTitle")
        top.addWidget(lbl)
        top.addStretch()
        self.selected_table_label = QtWidgets.QLabel("Seçili Masa: -")
        self.selected_table_label.setStyleSheet('background-color:none;')
        self.selected_table_label.setObjectName("SelectedTable")
        top.addWidget(self.selected_table_label)
        v.addLayout(top)

        # Sipariş tablosu
        self.order_table = QtWidgets.QTableWidget(0, 4)
        self.order_table.setHorizontalHeaderLabels(["Ürün", "Adet", "Birim Fiyat", "Ara Toplam"])
        self.order_table.horizontalHeader().setStretchLastSection(True)
        self.order_table.verticalHeader().setVisible(False)
        self.order_table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.order_table.setAlternatingRowColors(True)
        # Satır yüksekliğini resme uygun yapmak için bir varsayılan
        self.order_table.verticalHeader().setDefaultSectionSize(60)
        v.addWidget(self.order_table, 1)

        btns = QtWidgets.QHBoxLayout()
        remove_btn = QtWidgets.QPushButton("Seçiliyi Kaldır")
        remove_btn.clicked.connect(self.remove_selected_order_item)
        clear_btn = QtWidgets.QPushButton("Temizle")
        clear_btn.clicked.connect(self.clear_order)
        btns.addWidget(remove_btn)
        btns.addWidget(clear_btn)
        btns.addStretch()
        v.addLayout(btns)

        bottom = QtWidgets.QHBoxLayout()
        self.total_label = QtWidgets.QLabel("Toplam: ₺0")
        self.total_label.setObjectName("TotalLabel")
        bottom.addWidget(self.total_label)
        bottom.addStretch()
        self.confirm_btn = QtWidgets.QPushButton("Siparişi Onayla")
        self.confirm_btn.setProperty("accent", True)
        self.confirm_btn.clicked.connect(self.confirm_order)
        self.bitir_btn = QtWidgets.QPushButton("Siparişi Bitir")
        self.bitir_btn.setProperty("danger", True)
        self.bitir_btn.clicked.connect(lambda: self.siparisi_bitir(self.selected_table))
        bottom.addWidget(self.confirm_btn)
        bottom.addWidget(self.bitir_btn)
        v.addLayout(bottom)
        return wrap

    # ========== Veri İşlemleri ==========

    def _refresh_all(self):
        self.statusBar().showMessage("Yenileniyor...")
        self.overlay.start()
        QtWidgets.QApplication.processEvents()
        try:
            self.load_products()
            self.load_masa_api()
            self.refresh_menu_list()
        finally:
            self.overlay.stop()
            self.statusBar().showMessage("Güncellendi")

    def _toggle_theme(self):
        dark = self.property("dark") or False
        self.setProperty("dark", not dark)
        self.apply_styles()

    def _app_icon(self):
        pm = QtGui.QPixmap(64, 64)
        pm.fill(QtCore.Qt.transparent)
        p = QtGui.QPainter(pm)
        p.setRenderHint(QtGui.QPainter.Antialiasing)
        color = QtGui.QColor(90, 70, 50)
        p.setBrush(color)
        p.setPen(QtCore.Qt.NoPen)
        p.drawRoundedRect(8, 12, 48, 40, 10, 10)
        p.setBrush(QtGui.QColor(220, 200, 180))
        p.drawEllipse(16, 18, 32, 20)
        p.end()
        return QtGui.QIcon(pm)

    def show_toast(self, text, kind="info"):
        m = QtWidgets.QMessageBox(self)
        if kind == "error":
            m.setIcon(QtWidgets.QMessageBox.Critical)
            m.setWindowTitle("Hata")
        elif kind == "success":
            m.setIcon(QtWidgets.QMessageBox.Information)
            m.setWindowTitle("Başarılı")
        else:
            m.setIcon(QtWidgets.QMessageBox.Information)
            m.setWindowTitle("Bilgi")
        m.setText(text)
        m.exec_()

    # ---- API: Ürünler ----
    def load_products(self):
        try:
            r = self.session.get(URUN_API, timeout=self.timeout)
            r.raise_for_status()
            raw = r.json()
            menu_list = []
            categories = set()
            for item in raw:
                kategori = item.get("kategori")
                if isinstance(kategori, dict):
                    kategori = kategori.get("kategoriName", "Genel")
                else:
                    kategori = str(kategori) if kategori is not None else "Genel"
                rec = {
                    "id": item.get("id"),
                    "isim": item.get("isim", "Ürün"),
                    "fiyat": float(item.get("fiyat", 0)),
                    "kategori": kategori,
                    "resim": item.get("resim")
                }
                menu_list.append(rec)
                categories.add(kategori)
            self.MENU = menu_list
            self.CATEGORIES = ["Tümü"] + sorted(categories)
            self._rebuild_category_chips()
        except Exception as e:
            self.MENU = []
            self.CATEGORIES = ["Tümü"]
            self._rebuild_category_chips()
            self.show_toast(f"Ürünler alınamadı: {e}", "error")

    def _rebuild_category_chips(self):
        while self.category_flow.count():
            item = self.category_flow.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()
        self.category_buttons = []
        for i, cat in enumerate(self.CATEGORIES):
            b = PillButton(cat)
            if i == 0:
                b.setChecked(True)
            b.toggled.connect(self.refresh_menu_list)
            self.category_flow.addWidget(b)
            self.category_buttons.append(b)
        self.category_flow.addStretch()

    def _current_category(self):
        for b in self.category_buttons:
            if b.isChecked():
                return b.text()
        return "Tümü"

    # ---- API: Masalar ----
    def load_masa_api(self):
        while self.table_grid.count():
            i = self.table_grid.takeAt(0)
            w = i.widget()
            if w:
                w.deleteLater()
        try:
            r = self.session.get(MASA_API, timeout=self.timeout)
            r.raise_for_status()
            data = r.json()
            self._populate_tables(data)
        except Exception as e:
            self._populate_tables([])
            self.show_toast(f"Masa listesi alınamadı: {e}", "error")

    def _populate_tables(self, data):
        for i, masa in enumerate(data):
            masa_info = masa.get("masa", {})
            masa_no = masa_info.get("masaNumarası", i + 1)
            masa_id = masa_info.get("id", i + 1)
            durum = masa.get("durum")  # False=BOŞ, True=DOLU

            btn = QtWidgets.QPushButton(f"Masa {masa_no}")
            btn.setCursor(QtCore.Qt.PointingHandCursor)
            btn.setCheckable(True)
            btn.setProperty("masa_id", masa_id)
            btn.setFixedSize(120, 76)
            btn.setProperty("tableBusy", bool(durum))
            btn.clicked.connect(self.on_table_clicked)
            row, col = divmod(i, 2)
            self.table_grid.addWidget(btn, row, col)

    def _filter_tables(self):
        text = self.table_search.text().strip().lower()
        for i in range(self.table_grid.count()):
            w = self.table_grid.itemAt(i).widget()
            if not w:
                continue
            show = text in w.text().lower()
            w.setVisible(show)

    def on_table_clicked(self):
        sender = self.sender()
        masa_id = sender.property("masa_id")
        for i in range(self.table_grid.count()):
            w = self.table_grid.itemAt(i).widget()
            if w is not sender:
                w.setChecked(False)
        if sender.isChecked():
            self.selected_table = masa_id
            self.selected_table_label.setText(f"Seçili Masa: {masa_id}")
            self.load_siparis_for_table(masa_id)
        else:
            self.selected_table = None
            self.selected_table_label.setText("Seçili Masa: -")
            self.clear_order()

    # ---- API: Siparişler ----
    def load_siparis_for_table(self, masa_id):
        try:
            res = self.session.get(f"{SIPARIS_GET}{masa_id}", timeout=self.timeout)
            res.raise_for_status()
            data = res.json()
            self.order_items.clear()
            for siparis in data:
                if siparis.get("masa", {}).get("id") != masa_id:
                    continue
                if siparis.get("tamamlandi", True): # Sadece tamamlanmamış siparişleri al
                    continue
                for kalem in siparis.get("kalemler", []):
                    urun = kalem.get("urun", {})
                    kategori = urun.get("kategori")
                    if isinstance(kategori, dict):
                        kategori = kategori.get("kategoriName", "Genel")
                    else:
                        kategori = str(kategori) if kategori is not None else "Genel"
                    uid = urun.get("id")
                    self.order_items[uid] = {
                        "menu": {
                            "id": uid,
                            "isim": urun.get("isim", "Ürün"),
                            "fiyat": float(urun.get("fiyat", 0)),
                            "kategori": kategori,
                            "resim": urun.get("resim")
                        },
                        "qty": kalem.get("adet", 1)
                    }
            self._refresh_order_table()
        except Exception as e:
            self.show_toast(f"Sipariş yüklenemedi: {e}", "error")

    def siparis_kontrol(self, masa_id):
        try:
            url = f"{SIPARIS_GET}{masa_id}"
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            for siparis in data:
                if not siparis.get("tamamlandi", True): # Tamamlanmamış bir sipariş varsa döndür
                    return siparis.get("id")
            return None # Tamamlanmamış sipariş yoksa None döndür
        except Exception as e:
            self.show_toast(f"Sipariş kontrol hatası: {e}", "error")
            return None

    def siparis_olustur(self, masa_id):
        try:
            data = {"tamamlandi": False, "masa_id": masa_id}
            response = self.session.post(SIPARIS_OLUSTUR_URL, data=data, timeout=self.timeout)
            response.raise_for_status()
            siparis = response.json()
            self.masayiAktifHaleGetir(masa_id, False) # Masa durumunu "dolu" yap
            return siparis.get("id")
        except Exception as e:
            self.show_toast(f"Sipariş oluşturulamadı: {e}", "error")
            return None

    def masayiAktifHaleGetir(self, id_, durum):
        try:
            url = f'http://127.0.0.1:8000/api/siparis-olusturma/masa-update/{id_}'
            data = {"masaNumarası": id_, "durum": str(durum).lower()}
            self.session.put(url, data=data, timeout=self.timeout)
            self.load_masa_api() # Masa listesini yenile
        except Exception as e:
            self.show_toast(f"Masa durumu güncellenemedi: {e}", "error")

    def confirm_order(self):
        masa_id = self.selected_table
        if not masa_id:
            self.show_toast("Önce bir masa seçin.", "error")
            return
        if not self.order_items:
            self.show_toast("Sepet boş.", "error")
            return

        aktif_siparis = self.siparis_kontrol(masa_id)
        if not aktif_siparis:
            aktif_siparis = self.siparis_olustur(masa_id)
            if not aktif_siparis:
                return

        success, fail = [], []
        for data in self.order_items.values():
            menu = data['menu']
            qty = data['qty']
            payload = {"siparis_id": aktif_siparis, "urun_id": menu["id"], "adet": qty, "notlar": ""}
            try:
                res = self.session.post(SIPARIS_KALEMI_API, json=payload, timeout=self.timeout)
                if res.status_code == 201:
                    success.append(f"{menu['isim']} x{qty}")
                else:
                    fail.append(f"{menu['isim']} x{qty} (HTTP {res.status_code}: {res.text})")
            except Exception as e:
                fail.append(f"{menu['isim']} x{qty} (Hata: {e})")

        msg = []
        if success:
            msg.append("Başarıyla eklendi:\n" + "\n".join(success))
        if fail:
            msg.append("Eklenemeyen ürünler:\n" + "\n".join(fail))
        self.show_toast("\n\n".join(msg) if msg else "İşlem tamam.", "success")

        self.clear_order() # Sepeti temizle
        self.load_siparis_for_table(masa_id) # Masanın güncel siparişlerini tekrar yükle

    def siparisi_bitir(self, masa_id):
        if not masa_id:
            self.show_toast("Lütfen önce masa seçin.", "error")
            return
        try:
            url = f"http://127.0.0.1:8000/api/siparis-olusturma/siparis-kapat/{masa_id}"
            res = self.session.post(url, timeout=self.timeout)
            if res.status_code == 200:
                data = res.json()
                self.show_toast(data.get("Mesaj", "Sipariş kapatıldı."), "success")
                self.clear_order()
                self.selected_table = None
                self.selected_table_label.setText("Seçili Masa: -")
                self.masayiAktifHaleGetir(masa_id, True) 
                self.load_masa_api()
                self.apply_styles() 
            else:
                self.show_toast(f"Sipariş kapatılamadı!\n{res.text}", "error")
        except Exception as e:
            self.show_toast(f"Bağlantı hatası: {e}", "error")

    def _load_local_image(self, resim_path):
        """Yerel yoldan resim yükler."""
        if not resim_path:
            return None
        
        # API'den gelen yoldan sadece dosya adını al (ör: 'kahve.jpg')
        image_filename = os.path.basename(resim_path)
        full_path = os.path.join(IMAGE_BASE_PATH, image_filename)

        if os.path.exists(full_path):
            return QPixmap(full_path)
        return None

    def refresh_menu_list(self):
        text = self.search.text().strip().lower()
        cat = self._current_category()
        self.menu_list.clear()
        for m in self.MENU:
            if cat != "Tümü" and m['kategori'] != cat:
                continue
            if text and text not in m['isim'].lower():
                continue

            item = QtWidgets.QListWidgetItem()
            item_widget = QtWidgets.QWidget()
            item_layout = QtWidgets.QHBoxLayout(item_widget)
            item_layout.setContentsMargins(10, 10, 10, 10)
            item_layout.setSpacing(10)

            # Resim
            image_label = QtWidgets.QLabel()
            image_label.setFixedSize(64, 64)
            pixmap = self._load_local_image(m.get("resim"))
            if pixmap and not pixmap.isNull():
                image_label.setPixmap(pixmap.scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
            else:
                image_label.setText("Resim Yok")
                image_label.setAlignment(Qt.AlignCenter)
                image_label.setStyleSheet("color: #6b7280; font-size: 10px;")

            # Ürün bilgileri
            info_layout = QtWidgets.QVBoxLayout()
            info_layout.setSpacing(2)
            name_label = QtWidgets.QLabel(m['isim'])
            price_label = QtWidgets.QLabel(f"₺{m['fiyat']:.2f}")
            price_label.setStyleSheet("color: #6b7280; font-weight: 600;")
            info_layout.addWidget(name_label)
            info_layout.addWidget(price_label)

            item_layout.addWidget(image_label)
            item_layout.addLayout(info_layout)
            item_layout.addStretch()

            item.setSizeHint(item_widget.sizeHint())
            item.setData(QtCore.Qt.UserRole, m)

            self.menu_list.addItem(item)
            self.menu_list.setItemWidget(item, item_widget)

    def add_selected_menu_item(self):
        item = self.menu_list.currentItem()
        if not item and self.menu_list.count():
            item = self.menu_list.item(0)
        if not item:
            return
        m = item.data(QtCore.Qt.UserRole)
        qty = self.qty_spin.value()
        mid = m['id']
        if mid in self.order_items:
            self.order_items[mid]['qty'] += qty
        else:
            self.order_items[mid] = {'menu': m.copy(), 'qty': qty}
        self._refresh_order_table()

    def _refresh_order_table(self):
        self.order_table.setRowCount(0)
        total = 0
        for i, (mid, data) in enumerate(self.order_items.items()):
            menu = data['menu']
            qty = data['qty']
            price = float(menu.get('fiyat', 0))
            subtotal = qty * price
            total += subtotal

            self.order_table.insertRow(i)

            # Ürün adı ve resmi için custom widget
            item_widget = OrderItemWidget(data)
            self.order_table.setCellWidget(i, 0, item_widget)
            
            # Adet: spin widget ekle
            spin = QtWidgets.QSpinBox()
            spin.setMinimum(1)
            spin.setMaximum(99)
            spin.setValue(qty)
            spin.valueChanged.connect(lambda val, m_id=mid: self.on_qty_changed(m_id, val))
            self.order_table.setCellWidget(i, 1, spin)

            # Birim fiyat
            self.order_table.setItem(i, 2, QtWidgets.QTableWidgetItem(f"₺{price:.2f}"))
            
            # Ara toplam
            self.order_table.setItem(i, 3, QtWidgets.QTableWidgetItem(f"₺{subtotal:.2f}"))

            self.order_table.setRowHeight(i, 60) # Resim yüksekliğine uygun olarak satır yüksekliğini ayarla

        self.total_label.setText(f"Toplam: ₺{total:.2f}")

    def on_qty_changed(self, menu_id, new_qty):
        if menu_id in self.order_items:
            self.order_items[menu_id]['qty'] = new_qty
            self._refresh_order_table()

    def remove_selected_order_item(self):
        row = self.order_table.currentRow()
        if row < 0:
            return
        # `cellWidget` ile eklenen özel widget'ı al
        widget = self.order_table.cellWidget(row, 0)
        if isinstance(widget, OrderItemWidget):
            menu_id = widget.data.get('menu', {}).get('id')
            if menu_id in self.order_items:
                del self.order_items[menu_id]
                self._refresh_order_table()

    def clear_order(self):
        self.order_items.clear()
        self._refresh_order_table()

    # ========== Stil ==========

    def apply_styles(self):
        dark = self.property("dark") or False
        if dark:
            palette_bg = "#0f172a"  # slate-900
            card_bg = "#111827"     # gray-900
            card_border = "#1f2937"
            text_col = "#e5e7eb"     # gray-200
            subtext = "#9ca3af"
            accent = "#3b82f6"       # blue-500
            success = "#10b981"      # emerald-500
            danger = "#ef4444"       # red-500
            alt_row = "#1f2937"
        else:
            palette_bg = "#f0f4f8"
            card_bg = "#ffffff"
            card_border = "#e2e8f0"
            text_col = "#111827"
            subtext = "#6b7280"
            accent = "#3a7ef6"
            success = "#27ae60"
            danger = "#e74c3c"
            alt_row = "#f8fafc"

        qss = f"""
        QWidget {{
            background: {palette_bg};
            color: {text_col};
            font-family: 'Segoe UI', Arial;
            font-size: 13px;
        }}
        QLineEdit, QComboBox, QSpinBox {{
            background: {card_bg};
            border: 1px solid {card_border};
            padding: 8px; border-radius: 10px;
        }}
        QListWidget {{
            background: {card_bg};
            border: 1px solid {card_border};
            border-radius: 14px; padding: 6px;
        }}
        QListWidget::item {{
            padding: 0;
            margin: 6px;
        }}
        QListWidget::item:selected {{
            background: rgba(59,130,246,0.1);
            border: 1px solid {accent};
            border-radius: 10px;
        }}
        QTableWidget {{
            background: {card_bg};
            border: 1px solid {card_border};
            border-radius: 12px; gridline-color: {card_border};
        }}
        QHeaderView::section {{
            background: {alt_row}; border: none; padding: 10px; font-weight: 600;
        }}
        QTableWidget::item {{ padding: 8px; }}
        QTableWidget::item:alternate {{ background: {alt_row}; }}
        QTableWidget::item:selected {{
            background: rgba(59,130,246,0.12);
            border: 1px solid {accent};
        }}

        QPushButton {{
            background: {card_bg};
            border: 1px solid {card_border};
            padding: 8px 12px; border-radius: 12px;
        }}
        QPushButton:hover {{
            border-color: {accent};
        }}
        QPushButton[accent="true"] {{
            background: {success};
            color: white; font-weight: 600; border: none;
        }}
        QPushButton[danger="true"] {{
            background: {danger};
            color: white; font-weight: 600; border: none;
        }}
        QPushButton:checked {{
            background: {accent}; color: white; border: none;
        }}
        QPushButton[variant="pill"] {{
            border-radius: 16px; padding: 6px 14px;
        }}
        QPushButton[variant="pill"]:checked {{
            color: white;
            background: {accent};
        }}
        QLabel#AppTitle {{ font-size: 18px; font-weight: 700; }}
        QLabel#SectionTitle {{ font-size: 16px; font-weight: 600; }}
        QLabel#SelectedTable {{ color: {subtext}; font-weight: 600; }}
        QLabel#TotalLabel {{ font-size: 16px; font-weight: 700; }}

        ElevationFrame, QFrame[elev="1"], QFrame[elev="2"] {{
            background: {card_bg}; border: 1px solid {card_border}; border-radius: 16px;
        }}
        """
        self.setStyleSheet(qss)

        for i in range(self.table_grid.count()):
            w = self.table_grid.itemAt(i).widget()
            if isinstance(w, QtWidgets.QPushButton):
                busy = w.property("tableBusy")
                if busy:
                    w.setStyleSheet(w.styleSheet() + f"background:rgba(239,68,68,0.1); color:{danger};")
                else:
                    w.setStyleSheet(w.styleSheet() + f"background:rgba(16,185,129,0.1); color:{success};")

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    app.setApplicationName("Cafe Sipariş Modern")
    win = MasaSiparis()
    win.show()
    sys.exit(app.exec_())