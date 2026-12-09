


--SKENARIO 1: TRANSAKSI BERHASIL (COMMIT)
START TRANSACTION;

UPDATE transaksi_uji
SET total_nilai = 200000
WHERE id_transaksi = 101;

SELECT * FROM transaksi_uji
WHERE id_transaksi = 101;

COMMIT;


-- SKENARIO 2: TRANSAKSI DIBATALKAN (ROLLBACK)
START TRANSACTION;

UPDATE transaksi_uji
SET total_nilai = 90000
WHERE id_transaksi = 102;

ROLLBACK;

SELECT * FROM transaksi_uji
WHERE id_transaksi = 102;


-- SKENARIO 3: BEBERAPA OPERASI DALAM SATU TRANSAKSI
START TRANSACTION;

UPDATE transaksi_uji
SET total_nilai = 210000
WHERE id_transaksi = 101;

UPDATE transaksi_uji
SET total_nilai = 80000
WHERE id_transaksi = 102;

COMMIT;

SELECT * FROM transaksi_uji
WHERE id_transaksi IN (101, 102);


-- SKENARIO 4: TRANSAKSI DENGAN KESALAHAN
START TRANSACTION;

UPDATE transaksi_uji
SET total_nilai = 1100000
WHERE id_transaksi = 103;

-- Perintah berikut sengaja dibuat salah untuk pengujian
UPDATE transaksi_uji
SET kolom_tidak_ada = 1
WHERE id_transaksi = 103;
