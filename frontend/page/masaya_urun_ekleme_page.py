import sys
from PyQt5 import QtWidgets, QtCore
import requests

MASA_API = "http://127.0.0.1:8000/api/siparis-olusturma/masa-list/"
URUN_API = "http://127.0.0.1:8000/api/list/"
SIPARIS_KALEMI_API = "http://127.0.0.1:8000/api/siparis-olusturma/siparis-kalemi/create"
SIPARIS_LIST_API = "http://127.0.0.1:8000/api/siparis-olusturma/siparis-kalemi/list"


SIPARIS_OLUSTUR_URL='http://127.0.0.1:8000/api/siparis-olusturma/siparis-olustur/siparis-create'
SIPARIS_GET='http://127.0.0.1:8000/api/siparis-olusturma/siparis/'

class MasaSiparis(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cafe Sipariş Ekranı")
        self.resize(1200, 700)

        central = QtWidgets.QWidget()
        self.setCentralWidget(central)
        main_layout = QtWidgets.QHBoxLayout(central)
        main_layout.setContentsMargins(12,12,12,12)
        main_layout.setSpacing(12)

        # --- Sol: Masa Seçimi ---
        self.table_frame = QtWidgets.QFrame()
        self.table_frame.setMinimumWidth(240)
        self.table_frame.setMaximumWidth(300)
        left_layout = QtWidgets.QVBoxLayout(self.table_frame)
        left_layout.setContentsMargins(8,8,8,8)
        left_layout.setSpacing(8)

        title_tables = QtWidgets.QLabel("Masa Seçimi")
        title_tables.setObjectName("sectionTitle")
        left_layout.addWidget(title_tables)

        self.table_grid = QtWidgets.QGridLayout()
        self.table_grid.setSpacing(8)
        left_layout.addLayout(self.table_grid)

        self.selected_table_label = QtWidgets.QLabel("Seçili Masa: -")
        self.selected_table_label.setObjectName("selectedTable")
        left_layout.addStretch()
        left_layout.addWidget(self.selected_table_label)

        main_layout.addWidget(self.table_frame)

        # --- Orta: Menü ---
        self.center_frame = QtWidgets.QFrame()
        center_layout = QtWidgets.QVBoxLayout(self.center_frame)
        center_layout.setContentsMargins(8,8,8,8)
        center_layout.setSpacing(10)

        controls = QtWidgets.QHBoxLayout()
        self.search = QtWidgets.QLineEdit()
        self.search.setPlaceholderText("Ürün ara...")
        self.search.textChanged.connect(self.refresh_menu_list)
        controls.addWidget(self.search)

        self.category_combo = QtWidgets.QComboBox()
        self.category_combo.addItem("Tümü")
        self.MENU = self.UrunlerApi()
        categories = sorted(set([m["kategori"] if isinstance(m["kategori"], str) else str(m["kategori"]) for m in self.MENU]))
        for c in categories:
            self.category_combo.addItem(c)
        self.category_combo.currentIndexChanged.connect(self.refresh_menu_list)
        controls.addWidget(self.category_combo)
        center_layout.addLayout(controls)

        self.menu_list = QtWidgets.QListWidget()
        self.menu_list.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.menu_list.itemDoubleClicked.connect(self.add_selected_menu_item)
        center_layout.addWidget(self.menu_list)

        quick_layout = QtWidgets.QHBoxLayout()
        self.qty_spin = QtWidgets.QSpinBox()
        self.qty_spin.setMinimum(1)
        self.qty_spin.setMaximum(20)
        quick_layout.addWidget(QtWidgets.QLabel("Adet"))
        quick_layout.addWidget(self.qty_spin)
        add_btn = QtWidgets.QPushButton("Sepete Ekle")
        add_btn.clicked.connect(self.add_selected_menu_item)
        quick_layout.addWidget(add_btn)
        center_layout.addLayout(quick_layout)
        main_layout.addWidget(self.center_frame, 2)

        # --- Sağ: Sipariş Özeti ---
        self.right_frame = QtWidgets.QFrame()
        right_layout = QtWidgets.QVBoxLayout(self.right_frame)
        right_layout.setContentsMargins(8,8,8,8)
        right_layout.setSpacing(8)

        title_order = QtWidgets.QLabel("Sipariş Özeti")
        title_order.setObjectName("sectionTitle")
        right_layout.addWidget(title_order)

        self.order_table = QtWidgets.QTableWidget(0,4)
        self.order_table.setHorizontalHeaderLabels(["Ürün","Adet","Birim Fiyat","Ara Toplam"])
        self.order_table.horizontalHeader().setStretchLastSection(True)
        self.order_table.verticalHeader().setVisible(False)
        self.order_table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        right_layout.addWidget(self.order_table)

        actions_layout = QtWidgets.QHBoxLayout()
        remove_btn = QtWidgets.QPushButton("Seçiliyi Kaldır")
        remove_btn.clicked.connect(self.remove_selected_order_item)
        actions_layout.addWidget(remove_btn)

        clear_btn = QtWidgets.QPushButton("Temizle")
        clear_btn.clicked.connect(self.clear_order)
        actions_layout.addWidget(clear_btn)
        right_layout.addLayout(actions_layout)

        self.total_label = QtWidgets.QLabel("Toplam: ₺0")
        self.total_label.setObjectName("totalLabel")
        right_layout.addWidget(self.total_label)

        confirm_btn = QtWidgets.QPushButton("Siparişi Onayla")
        confirm_btn.setObjectName("confirmBtn")
        confirm_btn.clicked.connect(self.confirm_order)
        right_layout.addWidget(confirm_btn)

        # --- Yeni: Siparişi Bitir Butonu ---
        self.bitir_btn = QtWidgets.QPushButton("Siparişi Bitir")
        self.bitir_btn.setObjectName("finishBtn")
        self.bitir_btn.clicked.connect(lambda: self.siparisi_bitir(self.selected_table))
        right_layout.addWidget(self.bitir_btn)

        main_layout.addWidget(self.right_frame)

        self.selected_table = None
        self.order_items = {}
        self.load_masa_api()
        self.refresh_menu_list()
        self.apply_styles()

    def UrunlerApi(self):
        try:
            response = requests.get(URUN_API)
            response.raise_for_status()
            raw_data = response.json()
            menu_list = []
            for item in raw_data:
                kategori = item["kategori"]
                if isinstance(kategori, dict):
                    kategori = kategori.get("kategoriName","Genel")
                else:
                    kategori = str(kategori)
                menu_list.append({
                    "id": item["id"],
                    "isim": item["isim"],
                    "fiyat": float(item["fiyat"]),
                    "kategori": kategori,
                    "resim": item.get("resim")
                })
            return menu_list
        except Exception as e:
            print("API Hatası:", e)
            return []

    def load_masa_api(self):
        try:
            res = requests.get(MASA_API)
            res.raise_for_status()
            data = res.json()
            for i, masa in enumerate(data):
                masa_info = masa.get("masa", {})
                    
                btn = QtWidgets.QPushButton(f"Masa {masa_info.get('masaNumarası',i+1)}")
                btn.setCheckable(True)
                btn.clicked.connect(self.on_table_clicked)
                btn.setProperty("masa_id", masa_info.get("id",i+1))
                btn.setFixedSize(80,60)
                if masa.get('durum')==False:#BOŞ
                    btn.setStyleSheet('background-color:#F20707;')
                else:#DOLU
                    btn.setStyleSheet('background-color:#ACF213;')
                row, col = divmod(i,3)
                self.table_grid.addWidget(btn,row,col)
        except Exception as e:
            print("Masa API Hatası:", e)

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

            aktif_siparis = self.siparis_kontrol(masa_id)
            # if not aktif_siparis:
            #     self.siparis_olustur(masa_id)
            #     print("Yeni sipariş oluşturuldu.")
            self.load_siparis_for_table(masa_id)
        else:
            self.selected_table = None
            self.selected_table_label.setText("Seçili Masa: -")
            self.clear_order()

    def load_siparis_for_table(self, masa_id):
        try:
            res = requests.get(f'{SIPARIS_GET}{masa_id}')
            res.raise_for_status()
            data = res.json()
            self.order_items.clear()
            for siparis in data:
                if siparis.get("masa", {}).get("id") != masa_id:
                    continue
                if siparis.get("tamamlandi", True):  # TAMAMLANMIŞ siparişleri atla
                    continue
                for kalem in siparis.get("kalemler", []):
                    urun = kalem["urun"]
                    kategori = urun.get("kategori")
                    if isinstance(kategori, dict):
                        kategori = kategori.get("kategoriName", "Genel")
                    else:
                        kategori = str(kategori)
                    self.order_items[urun["id"]] = {
                        "menu": {
                            "id": urun["id"],
                            "isim": urun["isim"],
                            "fiyat": float(urun["fiyat"]),
                            "kategori": kategori
                        },
                        "qty": kalem["adet"]
                    }
            self._refresh_order_table()
        except Exception as e:
            print("Sipariş yükleme hatası:", e)

    def refresh_menu_list(self):
        text = self.search.text().strip().lower()
        cat = self.category_combo.currentText()
        self.menu_list.clear()
        for m in self.MENU:
            if cat != "Tümü" and m['kategori'] != cat:
                continue
            if text and text not in m['isim'].lower():
                continue
            item = QtWidgets.QListWidgetItem(f"{m['isim']}  —  ₺{m['fiyat']}")
            item.setData(QtCore.Qt.UserRole, m)
            self.menu_list.addItem(item)

    def add_selected_menu_item(self):
        item = self.menu_list.currentItem()
        if not item:
            if self.menu_list.count() == 0:
                return
            item = self.menu_list.item(0)
        m = item.data(QtCore.Qt.UserRole)
        qty = self.qty_spin.value()
        mid = m['id']
        if mid in self.order_items:
            self.order_items[mid]['qty'] += qty
        else:
            self.order_items[mid] = {'menu': m, 'qty': qty}
        self._refresh_order_table()

    def _refresh_order_table(self):
        self.order_table.setRowCount(0)
        total = 0
        for i, (mid, data) in enumerate(self.order_items.items()):
            menu = data['menu']
            qty = data['qty']
            price = menu['fiyat']
            subtotal = qty*price
            total += subtotal
            self.order_table.insertRow(i)
            self.order_table.setItem(i,0,QtWidgets.QTableWidgetItem(menu['isim']))
            spin = QtWidgets.QSpinBox()
            spin.setMinimum(1)
            spin.setMaximum(99)
            spin.setValue(qty)
            spin.valueChanged.connect(lambda val,m_id=mid:self.on_qty_changed(m_id,val))
            self.order_table.setCellWidget(i,1,spin)
            self.order_table.setItem(i,2,QtWidgets.QTableWidgetItem(f"₺{price}"))
            self.order_table.setItem(i,3,QtWidgets.QTableWidgetItem(f"₺{subtotal}"))
        self.total_label.setText(f"Toplam: ₺{total}")

    def on_qty_changed(self, menu_id, new_qty):
        if menu_id in self.order_items:
            self.order_items[menu_id]['qty'] = new_qty
            self._refresh_order_table()

    def remove_selected_order_item(self):
        row = self.order_table.currentRow()
        if row < 0:
            return
        item_name = self.order_table.item(row,0).text()
        to_remove = None
        for mid,data in list(self.order_items.items()):
            if data['menu']['isim'] == item_name:
                to_remove = mid
                break
        if to_remove:
            del self.order_items[to_remove]
            self._refresh_order_table()

    def clear_order(self):
        self.order_items.clear()
        self._refresh_order_table()


    def siparis_kontrol(self, masa_id):
        try:
            url = f"{SIPARIS_GET}{masa_id}"
            response = requests.get(url)
            data = response.json()  # bu artık bir liste
            # tamamlanmamış siparişi bul
            for siparis in data:
                if not siparis.get("tamamlandi", True):
                    return siparis["id"]
            return None
        except Exception as e:
            print("Hata meydana geldi", e)
            return None





    def confirm_order(self):
        masa_id = self.selected_table
        aktif_siparis = self.siparis_kontrol(masa_id)

        if not aktif_siparis:
            aktif_siparis = self.siparis_olustur(masa_id)   # <-- ID’yi al
            if not aktif_siparis:
                QtWidgets.QMessageBox.critical(self, "Hata", "Sipariş oluşturulamadı!")
                return

        
        if not self.selected_table:
            QtWidgets.QMessageBox.warning(self,"Uyarı","Önce bir masa seçin.")
            return
        if not self.order_items:
            QtWidgets.QMessageBox.warning(self,"Uyarı","Sepet boş.")
            return

        success_items = []
        failed_items = []
        for data in self.order_items.values():
            menu = data['menu']
            qty = data['qty']
            payload = {
                "siparis_id": aktif_siparis,
                "urun_id": menu["id"],
                "adet": qty,
                "notlar": ""
            }
            try:
                res = requests.post(SIPARIS_KALEMI_API,json=payload)
                if res.status_code==201:
                    success_items.append(f"{menu['isim']} x{qty}")
                else:
                    failed_items.append(f"{menu['isim']} x{qty}")
            except Exception as e:
                failed_items.append(f"{menu['isim']} x{qty} (Hata:{e})")

        msg = ""
        if success_items:
            msg += "Başarıyla eklendi:\n" + "\n".join(success_items) + "\n\n"
        if failed_items:
            msg += "Eklenemeyen ürünler:\n" + "\n".join(failed_items)
        QtWidgets.QMessageBox.information(self,"Sipariş Durumu",msg)
        self.clear_order()
        self.load_siparis_for_table(masa_id)  # Sipariş özetini yenile

    def siparisi_bitir(self, masa_id):
        if not masa_id:
            QtWidgets.QMessageBox.warning(self, "Uyarı", "Lütfen önce masa seçin.")
            return
        try:
            url = f"http://127.0.0.1:8000/api/siparis-olusturma/siparis-kapat/{masa_id}"
            res = requests.post(url)
            if res.status_code == 200:
                data = res.json()
                QtWidgets.QMessageBox.information(self, "Başarılı", data.get("Mesaj", "Sipariş kapatıldı."))
                self.clear_order()
                self.selected_table = None
                self.selected_table_label.setText("Seçili Masa: -")
                self.masayiAktifHaleGetir(masa_id,True)
                # Masaları güncelle (boş/dolu durumu değişmiş olur)
                self.load_masa_api()
            else:
                print(res.text)
                QtWidgets.QMessageBox.critical(self, "Hata", f"Sipariş kapatılamadı!\n{res.text}")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Hata", f"Bağlantı hatası: {e}")



    def masayiAktifHaleGetir(self,id,durum):
        try:
            url=f'http://127.0.0.1:8000/api/siparis-olusturma/masa-update/{id}'
            data={"masaNumarası":id,
                 "durum":str(durum).lower()}
            
            requests.put(url,data=data)
            self.load_masa_api()

        except Exception as e:
            print('Masa durumu',e)


    def siparis_olustur(self, masa_id):
        try:
            url = SIPARIS_OLUSTUR_URL
            data = {
                "tamamlandi": False,
                "masa_id": masa_id
            }
            response = requests.post(url=url, data=data)
            response.raise_for_status()
            siparis = response.json()
            self.masayiAktifHaleGetir(masa_id, False)
            print("Yeni sipariş:", siparis)
            return siparis.get("id")   # <-- sipariş id'yi geri döndür
        except Exception as e:
            print("Hata", e)
            return None


    def apply_styles(self):
        self.setStyleSheet(r"""
            QWidget { background: #f6f7fb; font-family: 'Segoe UI', Arial; }
            #sectionTitle { font-size: 18px; font-weight: 600; margin-bottom: 6px; }
            QPushButton { background: white; border: 1px solid #d0d3db; padding: 6px 8px; border-radius: 8px; }
            QPushButton::checked { background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 #6aa0ff, stop:1 #3a7ef6); color: white; }
            QLineEdit, QComboBox, QSpinBox { background: white; border: 1px solid #d0d3db; padding: 6px; border-radius: 6px; }
            QListWidget { background: white; border: 1px solid #e0e3ea; border-radius: 8px; }
            QTableWidget { background: white; border: 1px solid #e0e3ea; border-radius: 8px; }
            #totalLabel { font-size: 16px; font-weight: 700; margin-top: 8px; }
            #confirmBtn { background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 #2ecc71, stop:1 #27ae60); color: white; font-weight: 600; padding: 10px; }
            #finishBtn { background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 #e74c3c, stop:1 #c0392b); color: white; font-weight: 600; padding: 10px; }
        """)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MasaSiparis()
    window.show()
    sys.exit(app.exec_())
