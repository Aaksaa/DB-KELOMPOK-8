CREATE INDEX idx_transaksi_jenis_status_cover
    ON transaksi (jenis_transaksi, status_validasi, tanggal_transaksi, total_nilai);
