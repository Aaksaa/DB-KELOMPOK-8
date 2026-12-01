// W1. Menampilkan transaksi penjualan beserta detailnya, difilter berdasarkan jenis dan tanggal transaksi
db.transaksi_embed.find({
  jenis_transaksi: "PENJUALAN",
  tanggal_transaksi: { $gte: ISODate("2026-01-01"), $lt: ISODate("2027-01-01") }
}).sort({ tanggal_transaksi: -1 })

// W2. Kasir menambahkan transaksi penjualan beserta detailnya
db.transaksi_embed.insertOne({
  id_transaksi: 9999,
  tanggal_transaksi: ISODate("2026-12-01"),
  waktu_transaksi: NumberLong("55800000000"),   // 15:30
  keterangan: "Penjualan kasir",
  status_validasi: "Valid",
  id_pengguna: 2,
  total_nilai: NumberDecimal("75000.00"),
  jenis_transaksi: "PENJUALAN",
  detail_transaksi: [
    { no_item: 1, id_produk: 1, id_pelanggan: 1, id_pemasok: null, jumlah: 2,
      harga_satuan_actual: NumberDecimal("15000.00"), diskon_item: NumberDecimal("0.00"), subtotal: NumberDecimal("30000.00") },
    { no_item: 2, id_produk: 2, id_pelanggan: 1, id_pemasok: null, jumlah: 1,
      harga_satuan_actual: NumberDecimal("50000.00"), diskon_item: NumberDecimal("5000.00"), subtotal: NumberDecimal("45000.00") }
  ]
})

//bukti indeks
db.transaksi_embed.find({ jenis_transaksi: "PENJUALAN" })
  .sort({ tanggal_transaksi: -1 })
  .explain("executionStats")


//W3. Pemilik UMKM membaca transaksi (read-only)
  db.createRole({
  role: "bacaTransaksi",
  privileges: [
    { resource: { db: "praktikum_modul13", collection: "transaksi_embed" }, actions: ["find"] }
  ],
  roles: []
})

db.createUser({ user: "pemilik", pwd: passwordPrompt(), roles: ["bacaTransaksi"] })


//W4. Transaksi dan detail selalu dibaca bersamaan
db.transaksi_embed.findOne({ id_transaksi: 9999 })
// Bukti indeks terpakai
db.transaksi_embed.find({ jenis_transaksi: "Penjualan" })
  .sort({ tanggal_transaksi: -1 })
  .explain("executionStats")