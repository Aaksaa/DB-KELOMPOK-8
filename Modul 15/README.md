# Praktikum Basis Data - Modul 15
**Proyek Perancangan Basis Data**

Repository ini berisi rancangan, skrip database, serta dokumentasi untuk **[Modul Praktikum 15: Proyek Perancangan Basis Data](https://prasetiyoutomo.notion.site/Modul-Praktikum-15-Proyek-Perancangan-Basis-Data-42f33afba5e18030b844f175f46516b9)** pada mata kuliah Praktik Basis Data. Modul ini merupakan tahap finalisasi proyek: rancangan basis data diimplementasikan pada **MySQL/MariaDB** dan **DBMS tujuan migrasi**, lalu diuji melalui operasi **CRUD** pada DBMS tujuan.

---

## 📋 Deskripsi Modul
Modul ini berfokus pada perancangan basis data yang berangkat dari proses bisnis organisasi, pembuatan database sesuai rancangan, serta unjuk kerja operasi dasar pada DBMS tujuan migrasi. Kegiatan utama:
1. **Finalisasi Rancangan**: Meninjau proses bisnis, entitas, atribut, dan relasi agar sesuai dengan struktur database.
2. **Pembuatan Database**: Menyiapkan skrip pembuatan struktur dan data uji yang dapat dijalankan ulang dengan bersih.
3. **Unjuk Kerja CRUD**: Mendemonstrasikan `SELECT`, `INSERT`, `UPDATE`, dan `DELETE` pada DBMS tujuan migrasi.
4. **Pengemasan dan Presentasi**: Merapikan repositori serta menyiapkan demonstrasi hasil proyek.

---

## 📁 Struktur Direktori

```text
Modul 15/
├── assets/
│   ├── identifikasi_versi.png
│   └── identifikasi_versi_mongodb.png
├── mysql/
│   └── sumber_skema.sql
├── modul15.md
└── README.md
```

## 📂 Rincian Isi Folder

### 1. [`assets/`](./assets)
Menyimpan tangkapan layar sebagai bukti identifikasi lingkungan praktikum:
* **`identifikasi_versi.png`**: Identifikasi versi MySQL yang digunakan.
* **`identifikasi_versi_mongodb.png`**: Identifikasi versi MongoDB yang digunakan.

### 2. [`mysql/`](./mysql)
Berisi skrip database pada MySQL/MariaDB:
* **`sumber_skema.sql`**: DDL pembuatan database `praktikum_modul10` beserta 12 tabel proyek.

### 3. [`modul15.md`](./modul15.md)
Dokumen panduan praktikum Modul 15 yang memuat capaian pembelajaran, langkah kerja, lembar kerja, serta ketentuan luaran proyek.

---

## 🗄️ Skema Database
Skema sumber didefinisikan pada [`mysql/sumber_skema.sql`](./mysql/sumber_skema.sql) dan terdiri atas 12 tabel:

| No | Tabel | Keterangan |
| :---: | :--- | :--- |
| 1 | `PENGGUNA` | Data pengguna aplikasi. |
| 2 | `PELANGGAN` | Data pelanggan. |
| 3 | `PEMASOK` | Data pemasok. |
| 4 | `PRODUK` | Data produk beserta harga satuan baku. |
| 5 | `KAS_REKENING` | Data rekening kas. |
| 6 | `TRANSAKSI` | Data transaksi (penjualan, pembelian, pembayaran, kas pemilik). |
| 7 | `BUKTI_TRANSAKSI` | Data bukti transaksi. |
| 8 | `PEMBAYARAN` | Data pembayaran transaksi. |
| 9 | `TRANSAKSI_KAS_PEMILIK` | Data transaksi kas pemilik. |
| 10 | `DETAIL_PENJUALAN` | Rincian item transaksi penjualan. |
| 11 | `DETAIL_PEMBELIAN` | Rincian item transaksi pembelian. |
| 12 | `LAPORAN_KEUANGAN` | Data laporan keuangan. |

Struktur tersebut menggunakan `PRIMARY KEY` dan `FOREIGN KEY` untuk menjaga relasi antar-tabel, dengan `InnoDB` sebagai *storage engine*.

---

## 🔄 Alur Proyek
1. **Proses bisnis → rancangan database**: Setiap aktivitas organisasi dipetakan ke tabel/koleksi yang sesuai.
2. **Implementasi database**: Struktur dan data uji dibuat pada MySQL/MariaDB serta DBMS tujuan migrasi.
3. **Unjuk kerja CRUD**: Operasi `SELECT`, `INSERT`, `UPDATE`, dan `DELETE` dijalankan pada DBMS tujuan.
4. **Presentasi**: Alur proses bisnis, rancangan, dan hasil unjuk kerja didemonstrasikan.

---

## 📸 Cuplikan Identifikasi Versi

| MySQL | MongoDB |
| :---: | :---: |
| ![Versi MySQL](./assets/identifikasi_versi.png) | ![Versi MongoDB](./assets/identifikasi_versi_mongodb.png) |

---

## 🚧 Status Berkas
| Komponen | Status |
| :--- | :--- |
| Skema database MySQL/MariaDB | Tersedia |
| Identifikasi versi DBMS | Tersedia |
| Skrip CRUD pada DBMS tujuan | Belum tersedia di repositori |
| Bukti eksekusi CRUD | Belum tersedia di repositori |
| Lembar kerja Modul 15 | Belum tersedia di repositori |

---

## 🛠️ Teknologi yang Digunakan
* **DBMS Sumber**: MySQL/MariaDB
* **DBMS Tujuan Migrasi**: MongoDB
* **Client Tools**: MySQL CLI & MongoDB Shell (`mongosh`)
* **Dokumentasi**: Markdown
