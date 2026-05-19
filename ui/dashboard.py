from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QComboBox, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QGroupBox)
from PySide6.QtCore import Qt
from ui.chart_widget import DashboardChart  
import api.client as db                     

class DashboardToko(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Manajemen Penjualan Toko")
        self.setGeometry(80, 60, 1250, 800)
        self.selected_id, self.harga_map = None, {}
        self.init_ui()
        self.refresh_all_dashboard()

    def init_ui(self):
        main_widget = QWidget(); self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget); main_layout.setContentsMargins(25, 20, 25, 20); main_layout.setSpacing(20)
        top_layout = QHBoxLayout(); top_layout.setSpacing(25)
        
        crud_box = QGroupBox(); crud_grid = QVBoxLayout(crud_box); crud_grid.setContentsMargins(20, 20, 20, 20); crud_grid.setSpacing(8)
        lbl_f = QLabel("Form Manajemen Data"); lbl_f.setObjectName("judul_panel_besar"); crud_grid.addWidget(lbl_f); crud_grid.addSpacing(10)
        
        self.txt_produk = QLineEdit(); self.txt_produk.setPlaceholderText("Masukkan Nama Produk")
        self.cmb_kategori = QComboBox(); self.cmb_kategori.addItems(["Makanan", "Minuman", "Elektronik", "Pakaian", "ATK"])
        self.txt_harga = QLineEdit(); self.txt_harga.setPlaceholderText("Rp Harga Satuan (Angka)")
        self.txt_jumlah = QLineEdit(); self.txt_jumlah.setPlaceholderText("Jumlah Terjual (Angka)")
        
        for widget, label in [(self.txt_produk, "Nama Produk"), (self.cmb_kategori, "Kategori"), 
                              (self.txt_harga, "Harga Satuan (Rp)"), (self.txt_jumlah, "Jumlah Terjual")]:
            crud_grid.addWidget(QLabel(label)); crud_grid.addWidget(widget)
        crud_grid.addSpacing(15)

        btn_layout = QHBoxLayout(); btn_layout.setSpacing(6)
        self.btn_add = QPushButton("+ Tambah"); self.btn_add.setObjectName("btn_tambah")
        self.btn_edit = QPushButton("✏️ Simpan Edit"); self.btn_edit.setObjectName("btn_edit")
        self.btn_del = QPushButton("🗑️ Hapus"); self.btn_del.setObjectName("btn_hapus")
        
        for btn, slot in [(self.btn_add, self.aksi_tambah), (self.btn_edit, self.aksi_ubah), (self.btn_del, self.aksi_hapus)]:
            btn.clicked.connect(slot); btn_layout.addWidget(btn)
        crud_grid.addLayout(btn_layout); top_layout.addWidget(crud_box, stretch=4)

        table_box = QGroupBox(); table_layout = QVBoxLayout(table_box); table_layout.setContentsMargins(20, 20, 20, 20)
        h_layout = QHBoxLayout(); lbl_t = QLabel("Data Penjualan"); lbl_t.setObjectName("judul_panel_besar"); h_layout.addWidget(lbl_t); h_layout.addStretch()
        
        self.cmb_filter = QComboBox(); self.cmb_filter.addItems(["Semua Kategori", "Makanan", "Minuman", "Elektronik", "Pakaian", "ATK"]); self.cmb_filter.currentTextChanged.connect(self.refresh_all_dashboard)
        self.btn_refresh_manual = QPushButton("Refresh"); self.btn_refresh_manual.setObjectName("btn_refresh_kustom"); self.btn_refresh_manual.clicked.connect(self.refresh_all_dashboard)
        self.btn_export = QPushButton("📥 Export Gambar Chart"); self.btn_export.setObjectName("btn_export_kustom"); self.btn_export.clicked.connect(self.aksi_export_chart)
        
        for w in [QLabel("Filter: "), self.cmb_filter, self.btn_refresh_manual, self.btn_export]: h_layout.addWidget(w)
        table_layout.addLayout(h_layout)

        self.table = QTableWidget(); self.table.setColumnCount(6); self.table.setHorizontalHeaderLabels(["ID", "Tanggal", "Nama Produk", "Kategori", "Jumlah", "Total"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch); self.table.setSelectionBehavior(QTableWidget.SelectRows); self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setFocusPolicy(Qt.NoFocus); self.table.verticalHeader().setFocusPolicy(Qt.NoFocus); self.table.verticalHeader().sectionClicked.connect(self.klik_nomor_tabel)
        
        table_layout.addWidget(self.table); top_layout.addWidget(table_box, stretch=7); main_layout.addLayout(top_layout, stretch=5)

        chart_box = QGroupBox(); chart_layout = QVBoxLayout(chart_box); chart_layout.setContentsMargins(20, 20, 20, 20)
        lbl_c = QLabel("Dashboard Chart Penjualan"); lbl_c.setObjectName("judul_panel_besar"); chart_layout.addWidget(lbl_c)
        self.canvas = DashboardChart(self); chart_layout.addWidget(self.canvas); main_layout.addWidget(chart_box, stretch=4)

    def buat_notifikasi_kustom(self, tipe, judul, pesan):
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Information if tipe == "info" else QMessageBox.Warning if tipe == "warning" else QMessageBox.Question)
        if tipe == "question": msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        msg.setWindowTitle(judul); msg.setText(pesan); msg.setMinimumSize(380, 150); return msg

    def refresh_all_dashboard(self):
        self.table.setRowCount(0)
        for r_idx, r_data in enumerate(db.ambil_data_tabel(self.cmb_filter.currentText())):
            self.table.insertRow(r_idx)
            for c_idx, val in enumerate(r_data):
                item = QTableWidgetItem(str(val))
                if c_idx in [0, 1, 4, 5]: item.setTextAlignment(Qt.AlignCenter)
                self.table.setItem(r_idx, c_idx, item)
        data_b, data_l, self.harga_map = db.ambil_data_chart(); self.canvas.update_charts(data_b, data_l)

    def klik_nomor_tabel(self, row):
        self.selected_id = int(self.table.item(row, 0).text())
        self.txt_produk.setText(self.table.item(row, 2).text())
        self.cmb_kategori.setCurrentText(self.table.item(row, 3).text())
        self.txt_jumlah.setText(self.table.item(row, 4).text())
        self.txt_harga.setText(str(self.harga_map.get(self.selected_id, 0)))

    def reset_form_input(self):
        self.selected_id = None; self.txt_produk.clear(); self.txt_harga.clear(); self.txt_jumlah.clear(); self.cmb_kategori.setCurrentIndex(0)

    def aksi_tambah(self):
        try:
            p, k, h, q = self.txt_produk.text(), self.cmb_kategori.currentText(), int(self.txt_harga.text()), int(self.txt_jumlah.text())
            if not p: raise ValueError
            db.tambah_data(p, k, h, q, h*q); self.refresh_all_dashboard(); self.reset_form_input()
            self.buat_notifikasi_kustom("info", "Sukses", "Data Penjualan berhasil ditambahkan!\t\t").exec()
        except ValueError: self.buat_notifikasi_kustom("warning", "Error", "Input tidak valid! Periksa kembali data Anda.\t").exec()

    def aksi_ubah(self):
        if not self.selected_id: self.buat_notifikasi_kustom("warning", "Pilih Data", "Pilih data terlebih dahulu!\t").exec(); return
        try:
            p, k, h, q = self.txt_produk.text(), self.cmb_kategori.currentText(), int(self.txt_harga.text()), int(self.txt_jumlah.text())
            db.ubah_data(self.selected_id, p, k, h, q, h*q); self.refresh_all_dashboard(); self.reset_form_input()
            self.buat_notifikasi_kustom("info", "Sukses", "Data Penjualan berhasil diperbarui!\t\t").exec()
        except ValueError: self.buat_notifikasi_kustom("warning", "Error", "Gagal mengubah data! Cek format input.\t").exec()

    def aksi_hapus(self):
        if not self.selected_id: self.buat_notifikasi_kustom("warning", "Pilih Data", "Pilih data terlebih dahulu!\t").exec(); return
        if self.buat_notifikasi_kustom("question", "Hapus Data", f"Apakah Anda yakin ingin menghapus ID {self.selected_id}?\t").exec() == QMessageBox.Yes:
            db.hapus_data(self.selected_id); self.refresh_all_dashboard(); self.reset_form_input()
            self.buat_notifikasi_kustom("info", "Sukses", "Data Penjualan telah berhasil dihapus!\t").exec()

    def aksi_export_chart(self):
        from PySide6.QtWidgets import QFileDialog
        import os
        file_path, _ = QFileDialog.getSaveFileName(self, "Save Chart As", os.path.expanduser("~/Desktop/dashboard_chart.png"), "PNG Image (*.png)")
        if file_path:
            try:
                self.canvas.fig.savefig(file_path, dpi=300, facecolor=self.canvas.fig.get_facecolor(), edgecolor='none')
                self.buat_notifikasi_kustom("info", "Sukses", f"Grafik Dashboard berhasil diexport ke:\n{os.path.basename(file_path)}\t").exec()
            except Exception as e: self.buat_notifikasi_kustom("warning", "Error", f"Gagal mengexport chart: {str(e)}\t").exec()