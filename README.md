## Manajemen Penjualan Toko
Aplikasi ini merupakan sistem manajemen dan visualisasi data penjualan yang dibangun menggunakan framework PySide6 dan database SQLite. Proyek ini dirancang secara modular dengan memisahkan logika antarmuka pengguna (UI), pengolahan grafis menggunakan Matplotlib, dan interaksi database. Aplikasi ini memuat lebih dari 50 data transaksi mentah yang disajikan dalam bentuk tabel interaktif serta divisualisasikan langsung ke dalam dua jenis grafik statis dengan fitur manajemen data penuh (CRUD), penyaringan kategori (filter), penyegaran manual (refresh), hingga pengeksporan grafik ke dalam format gambar digital.

### Struktur Tabel Database
Data disimpan di dalam tabel penjualan dengan skema kolom sebagai berikut:
- id: INTEGER (Primary Key, Autoincrement) — ID unik transaksi otomatis
- tanggal: TEXT — Waktu transaksi format YYYY-MM-DD HH:MM.
- produk: TEXT — Nama barang yang terjual.
- kategori: TEXT — Jenis barang (Makanan, Minuman, Elektronik, Pakaian, ATK).
- jumlah: INTEGER — Kuantitas barang terjual (QTY).
- harga: INTEGER — Harga satuan barang.
- total: INTEGER — Hasil perkalian otomatis dari $Harga \times Jumlah$.

1. dashboard.py
File ini mengatur seluruh tata letak (Layout) aplikasi agar tetap rapi saat di-resize. Panel kiri berisi Form CRUD dan 3 tombol aksi (+ Tambah, Simpan Edit, Hapus) untuk manipulasi data. Panel kanan berisi QTableWidget untuk menampilkan data mentah dan filter kategori.

* Fitur Utama: Klik dipasang pada nomor baris paling kiri (verticalHeader). Saat diklik, satu baris penuh akan tersorot warna biru bersih tanpa kotak putus-putus, dan datanya langsung dilempar otomatis ke form edit di sebelah kiri.

2. chart_widget.py
File ini berfungsi menyematkan grafik Matplotlib langsung ke dalam layout PySide6. Menampilkan dua jenis chart secara berdampingan: Bar Chart di sebelah kiri (Total Pendapatan per Kategori) dan Line Chart di sebelah kanan (Tren Jumlah Unit Terjual). Grafik ini akan otomatis dibersihkan (.clear()) dan digambar ulang (.draw()) setiap kali ada perubahan data atau filter.

3. client.py
File lapisan data (data loader) yang berisi kueri SQL murni menggunakan library sqlite3. Bertanggung jawab atas fungsi ambil_data_tabel() untuk filter, fungsi eksekusi CRUD (INSERT, UPDATE, DELETE), serta fungsi fungsi agregat (SUM dan GROUP BY) untuk menyuplai data angka segar ke widget grafik.

4. style.qss
File QSS untuk menghias estetika aplikasi dengan tema Flat Design premium. Mengatur warna background, border melengkung panel, warna kontras tombol CRUD, dan menghilangkan border kotak putus-putus bawaan tabel. File ini juga memastikan nomor urut tabel ikut berubah warna biru secara seragam saat baris datanya dipilih.