SELECT id_transaksi,
       tanggal_transaksi,
       jenis_transaksi,
       status_validasi,
       total_nilai
  FROM transaksi
 WHERE jenis_transaksi = 'PENJUALAN'
   AND status_validasi = 'Valid'