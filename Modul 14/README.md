# Praktikum Basis Data - Modul 14
**Optimisasi Query, Transaksi, dan Evaluasi Jenis Basis Data**

Repository ini berisi jawaban, skrip implementasi, serta dokumentasi untuk **[Modul Praktikum 14: Optimisasi Query, Transaksi, dan Evaluasi Jenis Basis Data](https://prasetiyoutomo.notion.site/Modul-Praktikum-14-Optimisasi-Query-Transaksi-dan-Evaluasi-Jenis-Basis-Data-42833afba5e180419f74c95e5bd9de05)** pada mata kuliah Basis Data. Modul ini melanjutkan penerapan **Polyglot Persistence** dari Modul 13 dengan **MySQL** dan **MongoDB** sebagai DBMS yang digunakan.

---

## 📋 Gambaran Modul
Modul ini membahas optimisasi query, pengelolaan transaksi, serta evaluasi jenis basis data pada sistem yang menggunakan lebih dari satu DBMS. Cakupan kegiatan:
1. **Identifikasi Versi DBMS**: Memastikan versi MySQL dan MongoDB yang digunakan pada lingkungan praktikum.
2. **Identifikasi Storage Engine**: Memeriksa *storage engine* aktif pada masing-masing DBMS dan kaitannya dengan dukungan transaksi.
3. **Pembagian Data dan Workload**: Menentukan bagian data yang dikelola MySQL dan MongoDB sesuai karakteristik beban kerjanya.
4. **Optimisasi Query**: Membandingkan query sebelum dan sesudah penambahan indeks, serta menganalisis rencana eksekusinya melalui `EXPLAIN`.
5. **Transaksi**: Menguji operasi `COMMIT`, `ROLLBACK`, beberapa operasi dalam satu transaksi, dan penanganan kesalahan.
6. **Evaluasi Jenis Basis Data**: Membandingkan karakteristik basis data relasional dan dokumen berdasarkan hasil praktikum.

---

## 📁 Struktur Direktori

```text
Modul 14/
├── analysis/
│   └── performance-and-tradeoff.md
├── assets/
│   ├── diagram_pembagian.png
│   ├── Hasil-eksekusi-query-awal.png
│   ├── Hasil-EXPLAIN-sebelum-optimisasi.png
│   ├── Hasil-EXPLAINsesudahoptimisasi.png
│   ├── identifikasi_engine_mongodb.png
│   ├── identifikasi_engine_mysql.png
│   ├── identifikasi_versi_mongodb.png
│   └── identifikasi_versi_mysql.png
├── migration-script/
│   ├── config.json
│   ├── migrasi.py
│   └── requirements.txt
├── mysql/
│   ├── index-optimization.sql
│   ├── query-after.sql
│   ├── query-before.sql
│   └── transaction/
│       └── transaction-test.sql
└── README.md
```

## 📂 Rincian Isi Folder

### 1. [`analysis/`](./analysis)
Berisi analisis hasil praktikum:
* **`performance-and-tradeoff.md`**: Analisis performa dan *trade-off*. Berkas ini masih kosong dan akan dilengkapi.

### 2. [`assets/`](./assets)
Menyimpan seluruh tangkapan layar (*screenshot*) sebagai bukti pengerjaan, meliputi:
* **`identifikasi_versi_mysql.png`**: Identifikasi versi MySQL yang digunakan.
* **`identifikasi_versi_mongodb.png`**: Identifikasi versi MongoDB yang digunakan.
* **`identifikasi_engine_mysql.png`**: Hasil `SHOW ENGINES;` untuk melihat *storage engine* yang tersedia pada MySQL.
* **`identifikasi_engine_mongodb.png`**: Hasil `db.serverStatus().storageEngine` untuk melihat *storage engine* MongoDB.
* **`diagram_pembagian.png`**: Diagram pembagian data dan *workload* antara MySQL dan MongoDB.
* **`Hasil-eksekusi-query-awal.png`**: Hasil eksekusi query sebelum optimisasi.
* **`Hasil-EXPLAIN-sebelum-optimisasi.png`**: Rencana eksekusi query sebelum optimisasi.
* **`Hasil-EXPLAINsesudahoptimisasi.png`**: Rencana eksekusi query sesudah optimisasi.

### 3. [`migration-script/`](./migration-script)
Berisi skrip migrasi dan sinkronisasi data dari MariaDB/MySQL ke MongoDB:
* **`migrasi.py`**: Skrip Python untuk memantau tabel `TRANSAKSI`, `DETAIL_PENJUALAN`, dan `DETAIL_PEMBELIAN`, lalu menyinkronkan insert, update, dan delete ke koleksi `transaksi` dan `detail_transaksi` di MongoDB. Dapat dijalankan sebagai daemon, sekali jalan (`--once`), atau untuk mengatur ulang kredensial (`--setup`).
* **`config.json`**: Konfigurasi koneksi MySQL dan MongoDB.
* **`requirements.txt`**: Dependensi Python yang dibutuhkan, yaitu `pymongo` dan `mysql-connector-python`.

### 4. [`mysql/`](./mysql)
Berisi skrip SQL untuk pengujian optimisasi query dan transaksi:
* **`query-before.sql`**: Query awal untuk mengambil transaksi penjualan berstatus valid.
* **`index-optimization.sql`**: Pembuatan indeks `idx_transaksi_jenis_status_cover` pada tabel `transaksi`.
* **`query-after.sql`**: Query yang sama setelah indeks ditambahkan, digunakan untuk membandingkan hasil `EXPLAIN`.
* **`transaction/transaction-test.sql`**: Skenario pengujian transaksi, meliputi `COMMIT`, `ROLLBACK`, beberapa operasi dalam satu transaksi, dan transaksi dengan kesalahan.

---

## 🗺️ Pembagian Data dan Workload

Berdasarkan [`assets/diagram_pembagian.png`](./assets/diagram_pembagian.png), aplikasi **MikroKas** membagi datanya ke dua DBMS:

| DBMS | Peran | Data yang Dikelola |
| :--- | :--- | :--- |
| **MySQL** | Data master dan keuangan | `Pengguna`, `Pelanggan`, `Pemasok`, `Produk`, `Kas_Rekening`, `Pembayaran`, `Transaksi_Kas_Pemilik`, `Laporan_Keuangan`, `Bukti_Transaksi` |
| **MongoDB** | Data transaksi | `transaksi`, `detail_transaksi` |

Beban kerja (*workload*) pada MongoDB meliputi:
* Menampilkan riwayat transaksi penjualan lengkap beserta rincian itemnya secara bersamaan
* Input data transaksi baru oleh kasir yang mencakup header dan detail dalam satu operasi
* Pembacaan data historis transaksi oleh pemilik UMKM untuk keperluan audit atau laporan operasional
* Penanganan data yang volumenya terus bertambah pesat seiring waktu (high write throughput)

---

## 📸 Cuplikan Hasil Identifikasi

### Versi DBMS

| MySQL | MongoDB |
| :---: | :---: |
| ![Versi MySQL](./assets/identifikasi_versi_mysql.png) | ![Versi MongoDB](./assets/identifikasi_versi_mongodb.png) |

### Storage Engine

| MySQL | MongoDB |
| :---: | :---: |
| ![Engine MySQL](./assets/identifikasi_engine_mysql.png) | ![Engine MongoDB](./assets/identifikasi_engine_mongodb.png) |

### Diagram Pembagian Data
![Diagram Pembagian](./assets/diagram_pembagian.png)

---

## ⚡ Optimisasi Query

Query pada [`query-before.sql`](./mysql/query-before.sql) memfilter tabel `transaksi` berdasarkan `jenis_transaksi` dan `status_validasi`, lalu mengambil beberapa kolom untuk ditampilkan. Untuk mempercepat query tersebut, [`index-optimization.sql`](./mysql/index-optimization.sql) membuat indeks:

```sql
CREATE INDEX idx_transaksi_jenis_status_cover
    ON transaksi (jenis_transaksi, status_validasi, tanggal_transaksi, total_nilai);
```

Perbandingan rencana eksekusi sebelum dan sesudah indeks ditambahkan didokumentasikan pada:

| Sebelum Optimisasi | Sesudah Optimisasi |
| :---: | :---: |
| ![EXPLAIN Sebelum](./assets/Hasil-EXPLAIN-sebelum-optimisasi.png) | ![EXPLAIN Sesudah](./assets/Hasil-EXPLAINsesudahoptimisasi.png) |

Hasil eksekusi query awal tersedia pada [`assets/Hasil-eksekusi-query-awal.png`](./assets/Hasil-eksekusi-query-awal.png).

---

## 🔄 Pengujian Transaksi

[`mysql/transaction/transaction-test.sql`](./mysql/transaction/transaction-test.sql) menguji empat skenario pada tabel `transaksi_uji`:

| Skenario | Operasi |
| :--- | :--- |
| 1 | Transaksi berhasil dengan `COMMIT`. |
| 2 | Perubahan dibatalkan dengan `ROLLBACK`. |
| 3 | Beberapa operasi `UPDATE` dalam satu transaksi. |
| 4 | Transaksi dengan perintah yang sengaja salah untuk menguji penanganan kesalahan. |

---

## 🔐 Storage Engine dan Dukungan Transaksi
*Storage engine* yang digunakan menentukan dukungan terhadap transaksi dan konsistensi data:

| DBMS | Storage Engine | Dukungan Transaksi |
| :--- | :--- | :--- |
| **MySQL** | `InnoDB` (default) | Ya (ACID, *row-level locking*, *foreign key*) |
| **MongoDB** | `WiredTiger` | Ya (*multi-document transaction*) |

---

## 🛠️ Teknologi yang Digunakan
* **DBMS Relasional**: MySQL / MariaDB
* **DBMS Dokumen**: MongoDB
* **Client Tools**: MySQL CLI & MongoDB Shell (`mongosh`)
* **Bahasa Pemrograman**: Python 3 (`pymongo`, `mysql-connector-python`)
* **Visualisasi**: Draw.io / Mermaid
