mon# Praktikum Basis Data - Modul 15
**Proyek Perancangan Basis Data**

Repository ini berisi rancangan, skrip database, bukti unjuk kerja, serta dokumentasi untuk **[Modul Praktikum 15: Proyek Perancangan Basis Data](https://prasetiyoutomo.notion.site/Modul-Praktikum-15-Proyek-Perancangan-Basis-Data-42f33afba5e18030b844f175f46516b9)** pada mata kuliah Praktik Basis Data. Modul ini merupakan tahap finalisasi proyek: rancangan basis data diimplementasikan pada **MySQL/MariaDB** dan **DBMS tujuan migrasi**, lalu diuji melalui operasi **CRUD** pada DBMS tujuan.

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
│   ├── delete.png
│   ├── hasil_setelah_delete.png
│   ├── hasil_setelah_insert⁄create.png
│   ├── hasil_setelah_update.png
│   ├── identifikasi_versi_mongodb.png
│   ├── identifikasi_versi.png
│   ├── insert.png
│   ├── konektivitas_mongodb.png
│   ├── Struktur_mysql.png
│   ├── Stuktur_MongoDB.png
│   └── update.png
├── design/
│   ├── arsitektur_database_mysql_mongodb.png
│   └── erd_database_mikrokas.png
├── mysql/
│   ├── CRUD.js
│   └── sumber_skema.sql
└── README.md
```

## 📂 Rincian Isi Folder

### 1. [`design/`](./design)
Berisi visualisasi rancangan basis data proyek:
* **`erd_database_mikrokas.png`**: ERD database MikroKas yang memuat entitas, atribut, relasi, dan constraint.
* **`arsitektur_database_mysql_mongodb.png`**: Arsitektur pembagian data antara MySQL (data master dan keuangan) dan MongoDB (data transaksi), beserta referensi ID yang menghubungkan keduanya.

### 2. [`assets/`](./assets)
Menyimpan tangkapan layar sebagai bukti identifikasi, struktur database, dan unjuk kerja CRUD:
* **`identifikasi_versi.png`**: Identifikasi versi MySQL yang digunakan.
* **`identifikasi_versi_mongodb.png`**: Identifikasi versi MongoDB yang digunakan.
* **`konektivitas_mongodb.png`**: Bukti koneksi MongoDB Compass ke `localhost:27017` pada database `migrasi`.
* **`Struktur_mysql.png`**: Daftar 12 tabel pada MySQL beserta *storage engine* `InnoDB`.
* **`Stuktur_MongoDB.png`**: Daftar koleksi `transaksi` dan `detail_transaksi` pada MongoDB.
* **`insert.png`**: Eksekusi operasi *insert/create* dokumen transaksi uji.
* **`hasil_setelah_insert⁄create.png`**: Tampilan data setelah operasi *insert/create*.
* **`update.png`**: Eksekusi operasi *update* data transaksi uji.
* **`hasil_setelah_update.png`**: Tampilan data setelah operasi *update*.
* **`delete.png`**: Eksekusi operasi *delete* data transaksi uji.
* **`hasil_setelah_delete.png`**: Tampilan data setelah operasi *delete*.

### 3. [`mysql/`](./mysql)
Berisi skrip database dan skrip unjuk kerja CRUD:
* **`sumber_skema.sql`**: DDL pembuatan database `praktikum_modul10` beserta 12 tabel proyek.
* **`CRUD.js`**: Skrip MongoDB Shell untuk operasi **Create, Read, Update, Delete** pada koleksi `transaksi`.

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

## 🧩 Rancangan Database

### ERD Database MikroKas
![ERD Database MikroKas](./design/erd_database_mikrokas.png)

### Arsitektur Database MySQL–MongoDB
![Arsitektur Database MySQL-MongoDB](./design/arsitektur_database_mysql_mongodb.png)

---

## 🗂️ Cuplikan Struktur Database

| MySQL | MongoDB |
| :---: | :---: |
| ![Struktur MySQL](./assets/Struktur_mysql.png) | ![Struktur MongoDB](./assets/Stuktur_MongoDB.png) |

---

## 🔄 Unjuk Kerja CRUD pada MongoDB
Skrip operasi CRUD tersedia pada [`mysql/CRUD.js`](./mysql/CRUD.js) dan dijalankan pada database `migrasi`, koleksi `transaksi`:

| Operasi | Perintah Utama |
| :--- | :--- |
| **Create / Insert** | `db.transaksi.insertOne({ id_transaksi: 9999, ... })` |
| **Read** | `db.transaksi.find({ id_transaksi: 1 })` |
| **Update** | `db.transaksi.updateOne({ id_transaksi: 9999 }, { $set: { status_validasi: "Selesai" } })` |
| **Delete** | `db.transaksi.deleteOne({ id_transaksi: 9999 })` |

### Bukti Eksekusi

| Insert / Create | Hasil Setelah Insert |
| :---: | :---: |
| ![Insert](./assets/insert.png) | ![Hasil Insert](./assets/hasil_setelah_insert⁄create.png) |

| Update | Hasil Setelah Update |
| :---: | :---: |
| ![Update](./assets/update.png) | ![Hasil Update](./assets/hasil_setelah_update.png) |

| Delete | Hasil Setelah Delete |
| :---: | :---: |
| ![Delete](./assets/delete.png) | ![Hasil Delete](./assets/hasil_setelah_delete.png) |

---

## 📸 Cuplikan Identifikasi dan Konektivitas

### Versi DBMS

| MySQL | MongoDB |
| :---: | :---: |
| ![Versi MySQL](./assets/identifikasi_versi.png) | ![Versi MongoDB](./assets/identifikasi_versi_mongodb.png) |

### Konektivitas MongoDB Compass
![Konektivitas MongoDB](./assets/konektivitas_mongodb.png)

---

## 🛠️ Teknologi yang Digunakan
* **DBMS Sumber**: MySQL/MariaDB
* **DBMS Tujuan Migrasi**: MongoDB
* **Client Tools**: MySQL CLI, MongoDB Shell (`mongosh`), MongoDB Compass
* **Dokumentasi**: Markdown
