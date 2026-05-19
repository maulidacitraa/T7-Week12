import sqlite3
import os
import random
from datetime import datetime, timedelta

DB_NAME = 'toko.db'

def inisialisasi_database():
    if os.path.exists(DB_NAME): return
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS penjualan (
            id INTEGER PRIMARY KEY AUTOINCREMENT, tanggal TEXT, nama_produk TEXT,
            kategori TEXT, harga_satuan INTEGER, jumlah_terjual INTEGER, total_pendapatan INTEGER
        )
    ''')
    produk_master = {
        'Makanan': [('Keripik Kentang', 12000), ('Biskuit Cokelat', 8500), ('Roti Tawar', 15000)],
        'Minuman': [('Kopi Susu', 18000), ('Teh Botol', 5000), ('Susu UHT', 6500)],
        'Elektronik': [('Mouse Wireless', 85000), ('Earphone', 60000), ('Kabel Charger', 25000)],
        'Pakaian': [('Kaos Polos', 45000), ('Kemeja Flanel', 120000), ('Celana Pendek', 50000)],
        'ATK': [('Buku Tulis', 6000), ('Pulpen Gel', 5000), ('Pensil 2B', 3000)]
    }
    kategori_list = list(produk_master.keys())
    base_date = datetime.now() - timedelta(days=10)

    for _ in range(55):
        kat = random.choice(kategori_list)
        prod, harga = random.choice(produk_master[kat])
        qty = random.randint(1, 8)
        tgl = (base_date + timedelta(days=random.randint(0, 10))).strftime('%Y-%m-%d %H:%M')
        cursor.execute('''
            INSERT INTO penjualan (tanggal, nama_produk, kategori, harga_satuan, jumlah_terjual, total_pendapatan)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (tgl, prod, kat, harga, qty, (harga * qty)))
    conn.commit()
    conn.close()

def ambil_data_tabel(filter_kategori="Semua Kategori"):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if filter_kategori == "Semua Kategori":
        cursor.execute("SELECT id, tanggal, nama_produk, kategori, jumlah_terjual, total_pendapatan FROM penjualan ORDER BY id DESC")
    else:
        cursor.execute("SELECT id, tanggal, nama_produk, kategori, jumlah_terjual, total_pendapatan FROM penjualan WHERE kategori=? ORDER BY id DESC", (filter_kategori,))
    rows = cursor.fetchall()
    conn.close()
    return rows

def ambil_data_chart():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT kategori, SUM(total_pendapatan) FROM penjualan GROUP BY kategori")
    data_bar = cursor.fetchall()
    cursor.execute("SELECT kategori, SUM(jumlah_terjual) FROM penjualan GROUP BY kategori")
    data_pie = cursor.fetchall()
    cursor.execute("SELECT id, harga_satuan FROM penjualan")
    harga_map = dict(cursor.fetchall())
    conn.close()
    return data_bar, data_pie, harga_map

def tambah_data(prod, kat, harga, qty, total):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO penjualan (tanggal, nama_produk, kategori, harga_satuan, jumlah_terjual, total_pendapatan) VALUES (?,?,?,?,?,?)",
              (datetime.now().strftime('%Y-%m-%d %H:%M'), prod, kat, harga, qty, total))
    conn.commit()
    conn.close()

def ubah_data(id_data, prod, kat, harga, qty, total):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE penjualan SET nama_produk=?, kategori=?, harga_satuan=?, jumlah_terjual=?, total_pendapatan=? WHERE id=?",
              (prod, kat, harga, qty, total, id_data))
    conn.commit()
    conn.close()

def hapus_data(id_data):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM penjualan WHERE id=?", (id_data,))
    conn.commit()
    conn.close()