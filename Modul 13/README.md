# Praktikum Basis Data - Modul 13
**Perintah SQL dengan MySQL (Polyglot Persistence)**

Repository ini berisi jawaban, skrip implementasi, serta dokumentasi untuk **[Modul 13: Perintah SQL dengan MySQL](https://prasetiyoutomo.notion.site/Modul-13-Perintah-SQL-dengan-MySQL-42133afba5e18097a74afa700ba497ad)** pada mata kuliah Basis Data menggunakan **MySQL** dan **MongoDB** sebagai DBMS yang digunakan pada praktikum ini.

---

## 📋 Deskripsi Modul
Modul ini berfokus pada penerapan konsep **Polyglot Persistence**, yaitu penggunaan beberapa DBMS sesuai karakteristik workload masing-masing. Kegiatan utama dalam praktikum ini mencakup:
1. **Identifikasi Kebutuhan Migrasi**: Menentukan sebagian data proyek yang layak dimigrasikan dari MySQL ke DBMS tujuan beserta alasan teknisnya.
2. **Pemetaan Model Data**: Memetakan struktur relasional MySQL ke model data DBMS tujuan.
3. **Migrasi Data Awal**: Ekstraksi data terpilih dari MySQL, transformasi struktur, dan loading ke DBMS tujuan.
4. **Operasi CRUD & Pengujian Workload**: Implementasi operasi pengelolaan data serta pengujian query yang menjadi keunggulan DBMS tujuan.
5. **Validasi & Analisis Trade-off**: Membandingkan data sumber dengan hasil migrasi dan menjelaskan kelebihan/keterbatasan DBMS tujuan.

---

## 📁 Struktur Direktori

```text
Modul 13/
├── assets/
│   ├── Create_query.png
│   ├── Delete_query.png
│   ├── read_query.png
│   ├── Update_query.png
│   ├── data_sumber.png
│   ├── hasil_migrasi_menggunakan_tools.png
│   ├── identifikasi_versi_mongodb.png
│   ├── identifikasi_versi_mysql_laragon.jpeg
│   ├── mapping_mongodb.png
│   ├── workload_1.png
│   ├── workload_2.png
│   ├── workload_3.png
│   └── workload_4.png
├── diagram/
│   └── diagram_skema_tujuan.png
├── migration/
│   └── hasil_export_tools.relmig
├── query/
│   ├── contoh-data/
│   │   └── contoh-data.mongodb.js
│   ├── CRUD.js
│   ├── query_workload.js
│   └── skema_database_migrasi.js
├── sql/
│   ├── contoh_data_mysql.sql
│   └── sumber_skema.sql
└── README.md
```

## 📂 Rincian Isi Folder

### 1. [`assets/`](./assets)
Menyimpan seluruh tangkapan layar (*screenshot*) sebagai bukti pengerjaan, meliputi:
* **`identifikasi_versi_mysql_laragon.jpeg`**: Identifikasi versi MySQL yang digunakan sebagai DBMS sumber.
* **`identifikasi_versi_mongodb.png`**: Identifikasi versi MongoDB yang digunakan sebagai DBMS tujuan.
* **`data_sumber.png`**: Data sumber pada MySQL sebelum proses migrasi.
* **`mapping_mongodb.png`**: Pemetaan struktur tabel MySQL ke koleksi MongoDB.
* **`hasil_migrasi_menggunakan_tools.png`**: Hasil migrasi data menggunakan *migration tools*.
* **`Create_query.png`**, **`read_query.png`**, **`Update_query.png`**, **`Delete_query.png`**: Bukti eksekusi operasi CRUD pada MongoDB.
* **`workload_1.png`** s.d. **`workload_4.png`**: Bukti pengujian query yang menjadi keunggulan MongoDB.

### 2. [`diagram/`](./diagram)
Berisi visualisasi model data pada DBMS tujuan:
* **`diagram_skema_tujuan.png`**: Diagram skema MongoDB hasil pemetaan dari MySQL.

### 3. [`migration/`](./migration)
Berisi berkas hasil proses migrasi:
* **`hasil_export_tools.relmig`**: Berkas proyek hasil *export* dari migration tool yang memuat konfigurasi koneksi, pemetaan tabel, serta definisi koleksi tujuan (`transaksi` dan `detail_transaksi`).

### 4. [`query/`](./query)
Berisi skrip implementasi pada MongoDB menggunakan **MongoDB Shell (`mongosh`)**:
* **`skema_database_migrasi.js`**: Skrip pembuatan skema/database hasil migrasi pada MongoDB.
* **`CRUD.js`**: Skrip operasi **Create, Read, Update, Delete** pada koleksi hasil migrasi.
* **`query_workload.js`**: Skrip query untuk menguji *workload* yang menjadi keunggulan MongoDB.
* **`contoh-data/`**: Berisi **`contoh-data.mongodb.js`**, skrip untuk menyiapkan data contoh pada MongoDB.

### 5. [`sql/`](./sql)
Berisi skrip SQL untuk MySQL sebagai DBMS sumber:
* **`sumber_skema.sql`**: DDL pembuatan database dan tabel-tabel sumber.
* **`contoh_data_mysql.sql`**: DML untuk mengisi data contoh ke tabel-tabel sumber.

---

## 🌊 Visualisasi Alur Migrasi

### Diagram Skema Tujuan
![Diagram Skema Tujuan](./diagram/diagram_skema_tujuan.png)

### Sumber Data dan Pemetaan

| Data Sumber MySQL | Pemetaan ke MongoDB |
| :---: | :---: |
| ![Data Sumber](./assets/data_sumber.png) | ![Mapping MongoDB](./assets/mapping_mongodb.png) |

### Hasil Migrasi
![Hasil Migrasi Menggunakan Tools](./assets/hasil_migrasi_menggunakan_tools.png)

---

## 🗄️ Skema Sumber MySQL

Skema sumber didefinisikan pada [`sql/sumber_skema.sql`](./sql/sumber_skema.sql) dan terdiri atas 12 tabel:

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

Data contoh untuk tabel-tabel tersebut tersedia pada [`sql/contoh_data_mysql.sql`](./sql/contoh_data_mysql.sql). Dari skema tersebut, proses migrasi memilih data **transaksi** dan **rincian transaksi** sebagai bagian yang paling sesuai untuk dipindahkan ke MongoDB.

---

## 🔄 Pemetaan Data

Data terpilih dari MySQL dimigrasikan menjadi dua koleksi (*collection*) pada MongoDB:

| Sumber (MySQL) | Koleksi Tujuan (MongoDB) | Field Utama |
| :--- | :--- | :--- |
| `TRANSAKSI` | `transaksi` | `_id`, `id_transaksi`, `tanggal_transaksi`, `waktu_transaksi`, `keterangan`, `status_validasi`, `id_pengguna`, `total_nilai`, `jenis_transaksi` |
| `DETAIL_PENJUALAN` / `DETAIL_PEMBELIAN` | `detail_transaksi` | `_id`, `id_transaksi`, `no_item`, `id_produk`, `id_pelanggan`/`id_pemasok`, `jumlah`, `harga_satuan_actual`, `diskon_item`, `subtotal` |

Nilai `_id` pada MongoDB dibuat secara otomatis (*generated*) dengan penamaan field menggunakan format **`snake_case`**, sehingga struktur dokumen tetap konsisten dengan skema sumber. Relasi antara transaksi dan rinciannya tetap dipertahankan melalui field `id_transaksi`.

---

## 📸 Cuplikan Hasil Eksekusi

### Identifikasi Versi DBMS

| MySQL (Laragon) | MongoDB |
| :---: | :---: |
| ![Versi MySQL](./assets/identifikasi_versi_mysql_laragon.jpeg) | ![Versi MongoDB](./assets/identifikasi_versi_mongodb.png) |

### Operasi CRUD

| Create | Read |
| :---: | :---: |
| ![Create](./assets/Create_query.png) | ![Read](./assets/read_query.png) |

| Update | Delete |
| :---: | :---: |
| ![Update](./assets/Update_query.png) | ![Delete](./assets/Delete_query.png) |

### Pengujian Workload

| Workload 1 | Workload 2 |
| :---: | :---: |
| ![Workload 1](./assets/workload_1.png) | ![Workload 2](./assets/workload_2.png) |

| Workload 3 | Workload 4 |
| :---: | :---: |
| ![Workload 3](./assets/workload_3.png) | ![Workload 4](./assets/workload_4.png) |

---

## 🛠️ Teknologi yang Digunakan
* **DBMS Sumber**: MySQL (Laragon)
* **DBMS Tujuan**: MongoDB
* **Client Tools**: MongoDB Shell (`mongosh`) & MongoDB Compass
* **Migration Tool**: Relational Migration Tool (berkas `.relmig`)
