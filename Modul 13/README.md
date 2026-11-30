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




```

## 📂 Rincian Isi Folder

### 1. [`dokumentasi/`](./dokumentasi)
Berisi dokumen laporan dalam format PDF:
* **`lembar_kerja_praktikum.pdf`**: Lembar kerja praktikum (identitas kelompok, analisis migrasi, pemetaan struktur data, hasil migrasi, pengujian operasi, analisis trade-off).
* **`analisis_tradeoff.pdf`**: Analisis kelebihan dan keterbatasan DBMS tujuan dibandingkan MySQL.
* **`laporan_modul13.pdf`**: Laporan lengkap seluruh tahapan pengerjaan Modul 13.

### 2. [`diagram/`](./diagram)
Berisi visualisasi alur migrasi:
* **`alur_migrasi.png`**: Diagram alur **MySQL → Seleksi Data → Transformasi Struktur → Migrasi → Implementasi dan Pengujian**.

### 3. [`mysql/`](./mysql)
Berisi skema dan data sumber dari MySQL:
* **`source-schema-and-data/`**: Skema dan data tabel MySQL yang menjadi sumber migrasi.

### 4. [`migration/`](./migration)
Berisi skrip tiga tahap migrasi:
* **`extraction/`**: Skrip ekstraksi data terpilih dari MySQL.
* **`transformation/`**: Skrip transformasi data sesuai kebutuhan DBMS tujuan.
* **`loading/`**: Skrip loading data ke DBMS tujuan.

### 5. [`target-dbms/`](./target-dbms)
Berisi implementasi pada DBMS tujuan:
* **`structure/`**: Struktur data pada DBMS tujuan.
* **`crud/`**: Skrip operasi Create, Read, Update, Delete.
* **`workload-query/`**: Query pengujian sesuai workload yang menjadi alasan migrasi.

### 6. [`assets/`](./assets)
Menyimpan seluruh tangkapan layar (*screenshot*) sebagai bukti pengerjaan, meliputi identifikasi DBMS, skema sumber, proses migrasi, hasil operasi, pengujian workload, dan validasi data.

### 7. [`evidence/`](./evidence)
Folder untuk menyimpan bukti pengerjaan sesuai struktur repository yang disarankan pada modul.

---
<!--
## 🌊 Visualisasi Alur Migrasi

### Diagram Alur Migrasi
![Diagram Alur Migrasi](./diagram/alur_migrasi.png)

### Visualisasi Tahapan Migrasi

| Skema Sumber MySQL | Hasil Migrasi DBMS Tujuan |
| :---: | :---: |
| ![Skema MySQL](./assets/skema-mysql-sumber.png) | ![Hasil Migrasi](./assets/hasil-migrasi.png) |

---

## 📸 Cuplikan Hasil Eksekusi

| Koneksi DBMS Tujuan | Hasil Pengujian Operasi |
| :---: | :---: |
| ![Koneksi](./assets/koneksi-client.png) | ![Hasil Operasi](./assets/hasil-operasi.png) |

| Hasil Pengujian Workload | Validasi Data |
| :---: | :---: |
| ![Workload](./assets/hasil-workload.png) | ![Validasi](./assets/validasi-data.png) |
-->
---

## 🛠️ Teknologi yang Digunakan
* **DBMS Sumber**: MySQL
* **DBMS Tujuan**: MongoDB
* **Client Tools**: MongoDB Shell (`mongosh`) & MongoDB Compass