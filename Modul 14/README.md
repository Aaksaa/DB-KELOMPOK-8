# Praktikum Basis Data - Modul 14
**Optimisasi Query, Transaksi, dan Evaluasi Jenis Basis Data**

Repository ini berisi jawaban, skrip implementasi, serta dokumentasi untuk **[Modul Praktikum 14: Optimisasi Query, Transaksi, dan Evaluasi Jenis Basis Data](https://prasetiyoutomo.notion.site/Modul-Praktikum-14-Optimisasi-Query-Transaksi-dan-Evaluasi-Jenis-Basis-Data-42833afba5e180419f74c95e5bd9de05)** pada mata kuliah Basis Data. Modul ini melanjutkan penerapan **Polyglot Persistence** dari Modul 13 dengan **MySQL** dan **MongoDB** sebagai DBMS yang digunakan.

---

## 📋 Gambaran Modul
Modul ini membahas optimisasi query, pengelolaan transaksi, serta evaluasi jenis basis data pada sistem yang menggunakan lebih dari satu DBMS. Cakupan kegiatan yang direncanakan:
1. **Identifikasi Versi DBMS**: Memastikan versi MySQL dan MongoDB yang digunakan pada lingkungan praktikum.
2. **Identifikasi Storage Engine**: Memeriksa *storage engine* aktif pada masing-masing DBMS dan kaitannya dengan dukungan transaksi.
3. **Pembagian Data dan Workload**: Menentukan bagian data yang dikelola MySQL dan MongoDB sesuai karakteristik beban kerjanya.
4. **Optimisasi Query**: Menganalisis dan mengoptimalkan query pada data yang tersebar di kedua DBMS.
5. **Transaksi dan Konsistensi**: Menguji operasi transaksi serta menjaga konsistensi data lintas DBMS melalui referensi ID.
6. **Evaluasi Jenis Basis Data**: Membandingkan karakteristik basis data relasional dan dokumen berdasarkan hasil praktikum.


---

## 📁 Struktur Direktori

```text
Modul 14/
├── assets/
│   ├── diagram_pembagian.png
│   ├── identifikasi_engine_mongodb.png
│   ├── identifikasi_engine_mysql.png
│   ├── identifikasi_versi_mongodb.png
│   └── identifikasi_versi_mysql.png
├── query/

...

└── README.md
```

## 📂 Rincian Isi Folder

### 1. [`assets/`](./assets)
Menyimpan seluruh tangkapan layar (*screenshot*) sebagai bukti pengerjaan, meliputi:
* **`identifikasi_versi_mysql.png`**: Identifikasi versi MySQL yang digunakan.
* **`identifikasi_versi_mongodb.png`**: Identifikasi versi MongoDB yang digunakan.
* **`identifikasi_engine_mysql.png`**: Hasil `SHOW ENGINES;` untuk melihat *storage engine* yang tersedia pada MySQL.
* **`identifikasi_engine_mongodb.png`**: Hasil `db.serverStatus().storageEngine` untuk melihat *storage engine* MongoDB.
* **`diagram_pembagian.png`**: Diagram pembagian data dan *workload* antara MySQL dan MongoDB.

### 2. [`query/`](./query)
Folder ini disiapkan untuk skrip optimisasi query, transaksi, dan pengujian konsistensi data.
> Saat ini folder masih kosong dan akan diisi selama pengerjaan modul berlangsung.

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

## 🔐 Storage Engine dan Dukungan Transaksi
*Storage engine* yang digunakan menentukan dukungan terhadap transaksi dan konsistensi data:

| DBMS | Storage Engine | Dukungan Transaksi |
| :--- | :--- | :--- |
| **MySQL** | `InnoDB` (default) | Ya (ACID, *row-level locking*, *foreign key*) |
| **MongoDB** | `WiredTiger` | Ya (*multi-document transaction*) |

---

## 🛠️ Teknologi yang Digunakan
* **DBMS Relasional**: MySQL
* **DBMS Dokumen**: MongoDB
* **Client Tools**: MySQL CLI & MongoDB Shell (`mongosh`)
* **Visualisasi**: Draw.io / Mermaid
