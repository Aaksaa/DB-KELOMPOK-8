<div data-importer="techs" align="center">
  <img width="12" />
  <img src="https://skillicons.dev/icons?i=nix" height="175" alt=""  />
</div>

# DB-KELOMPOK-8 (Tugas Praktikum Basis Data)

Repository ini merupakan bagian dari tugas praktikum basis data pada **Kelompok 8 (Kelompok NixOS)**. Repository ini mendokumentasikan seluruh rangkaian praktikum mulai dari Modul 9 hingga Modul terakhir, mencakup materi normalisasi, DBMS & aplikasi basis data, perkembangan DBMS, optimasi query, kontrol akses hingga proses migrasi ke DBMS lain.

## 👥 Anggota Kelompok

| No  | GitHub Username                                   | Nama Lengkap                 | NPM       |
| --- | ------------------------------------------------- | ---------------------------- | --------- |
| 1   | [bramantabgsss](https://github.com/bramantabgsss) | Bramanta Setya Bagaskara     | 264311009 |
| 2   | [EdgarRizki01](https://github.com/EdgarRizki01)   | Edgar Rizki Putra Novarianto | 264311013 |
| 3   | [Aaksaa](https://github.com/Aaksaa)               | Rifqi Adyasta Mahardika      | 264311029 |

## 📚 Daftar Modul

### [Modul 9: Redundansi dan Denormalisasi](./Modul%209)

Melakukan query JOIN pada data, denormalisasi basis data serta melakukan pembuktian bahwa basis data telah dinormalisasi.

### [Modul 10: DBMS dan Aplikasi Basis Data](./Modul%2010)

Mengidentifikasi RDBMS dan versinya yang sedang digunakan, menjelaskan arsitektur sistem yang akan dirancang, melakukan implementasi DDL dan DML untuk operasi CRUD pada basis data, menguji integritas data serta melakukan analisis performa basis data yang telah dirancang.

### [Modul 11: Perkembangan DBMS dan Lingkup Penerapan Basis Data](./Modul%2011)

Melakukan perbandingan terhadap beberapa RDBMS lain, implementasi data pada JSON dan implementasi data pada pemodelan berorientasi objek.

### [Modul 12: Konsep Pemrosesan Query Basis Data](./Modul%2012)

Melakukan migrasi data, eksekusi query kompleks pada domain transportasi, implementasi dan pengujian DCL (_Data Control Language_) untuk manajemen hak akses, serta melakukan analisis performa melalui _query cost_ dan visualisasi _query tree_.

### [Modul 13: Perintah SQL dengan MySQL](./Modul%2013)

Melakukan migrasi sebagian data proyek dari MySQL ke DBMS tujuan (_Polyglot Persistence_), memetakan struktur data relasional ke model DBMS tujuan, mengimplementasikan operasi pengelolaan data, serta melakukan pengujian dan analisis trade-off.

### [Modul 14: Optimisasi Query, Transaksi, dan Evaluasi Jenis Basis Data](./Modul%2014)

Mengidentifikasi versi dan _storage engine_ MySQL serta MongoDB, memetakan pembagian data dan _workload_, melakukan migrasi data, mengoptimalkan query melalui indeks dan `EXPLAIN`, menguji transaksi, serta mengevaluasi performa dan jenis basis data.

### [Modul 15: Proyek Perancangan Basis Data](./Modul%2015)

Merancang ERD dan arsitektur database MikroKas, mengimplementasikan skema MySQL/MariaDB serta koleksi MongoDB, dan mendemonstrasikan operasi CRUD (`INSERT`, `SELECT`, `UPDATE`, `DELETE`) pada DBMS tujuan migrasi beserta bukti eksekusinya.

## 📂 Struktur Repository

```
DB-KELOMPOK-8/
├── Modul 9/       # Redundansi dan Denormalisasi
├── Modul 10/      # DBMS dan Aplikasi Basis Data
├── Modul 11/      # Perkembangan DBMS dan Lingkup Penerapan Basis Data
├── Modul 12/      # Konsep Pemrosesan Query Basis Data
├── Modul 13/      # Perintah SQL dengan MySQL
├── Modul 14/      # Optimisasi Query, Transaksi, dan Evaluasi Jenis Basis Data
├── Modul 15/      # Proyek Perancangan Basis Data
├──.gitattributes  # Untuk Deteksi Language SQL
└── README.md      # Dokumentasi Utama
```

Setiap folder modul memiliki `README.md` tersendiri yang berisi penjelasan detail, serta dokumentasi pendukung (seperti script SQL, laporan, dsb.).

## 🛠️ Tools & Lingkungan

| Kategori        | Software                                                                                             | Kegunaan                                                                 |
| --------------- | ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| RDBMS           | MySQL / MariaDB                                                                                      | DBMS utama untuk sebagian besar modul praktikum                                 |
| NoSQL           | MongoDB                                                                                              | Implementasi data JSON & Polyglot Persistence           |
| Database Client | DBeaver, phpMyAdmin, MySQL/MariaDB CLI, [DBX](https://github.com/t8y2/dbx), Mongosh, MongoDB Compass | Menjalankan query, ekspor/impor data, mengatur dan memanajemen database|
| Editor / IDE    | VS Code, JetBrains IDE                                                                               | Menulis script SQL dan dokumentasi                                       |
| Version Control | Git & GitHub                                                                                         | Manajemen repository dan kolaborasi kelompok                             |
| Sistem Operasi  | Windows 11 & Linux Distro                                                                            | Lingkungan pengerjaan praktikum                                          |
| Dokumentasi     | Markdown, PDF, Draw.io / Mermaid                                                                     | Laporan, diagram arsitektur, visualisasi query tree                      |

> Catatan: versi spesifik RDBMS dan dependensi lain dijelaskan pada masing-masing modul.

## 📸 Screenshot Praktikum

Kumpulan tangkapan layar penggunaan **software yang digunakan** untuk pengembangan database selama praktikum:

| No  | Sumber   | Alat Digunakan  | Screenshot                                                                                   |
| --- | -------- | --------------- | -------------------------------------------------------------------------------------------- |
| 1   | Modul 10 | MySQL CLI       | <img src="./Modul 10/assets/Engine.png" width="360" alt="MySQL/MariaDB CLI" />               |
| 2   | Modul 10 | phpMyAdmin      | <img src="./Modul 10/assets/uji-rollback.png" width="360" alt="phpMyAdmin" />                |
| 3   | Modul 11 | DBeaver         | <img src="./Modul 11/assets/insert_json.png" width="360" alt="DBeaver" />                    |
| 4   | Modul 12 | Mongosh (CLI)   | <img src="./Modul 12/assets/uji-izin-akses-gagal.png" width="360" alt="Mongosh" />           |
| 5   | Modul 12 | DBX             | <img src="./Modul 12/assets/koneksi_client-dbx.png" width="360" alt="DBX" />                 |
| 6   | Modul 12 | MongoDB Compass | <img src="./Modul 12/assets/koneksi-client-compass.png" width="360" alt="MongoDB Compass" /> |
| 7   | Modul 13 | Laragon         | <img src="./Modul 13/assets/identifikasi_versi_mysql_laragon.jpeg" width="360" alt="Laragon" /> |
