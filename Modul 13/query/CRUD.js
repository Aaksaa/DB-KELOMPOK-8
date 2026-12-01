// Create
db.transaksi.insertOne({
  id_transaksi: 9999,
  tanggal_transaksi: ISODate("2026-12-01"),
  waktu_transaksi: NumberLong("55800000"),   // 15:30 dalam milidetik
  keterangan: "Tes CRUD",
  status_validasi: "Pending",
  id_pengguna: 1,
  total_nilai: NumberDecimal("30000"),
  jenis_transaksi: "Penjualan"
})

db.detail_transaksi.insertOne({
  id_transaksi: 9999,
  no_item: 1,
  id_produk: 1,
  id_pelanggan: 1,
  id_pemasok: null,
  jumlah: 2,
  harga_satuan_actual: NumberDecimal("15000"),
  diskon_item: NumberDecimal("0"),
  subtotal: NumberDecimal("30000")
})

// Read
db.transaksi.find().limit(5)

db.transaksi.findOne({ id_transaksi: 9999 })

db.detail_transaksi.find({ id_transaksi: 9999 })

//Update
db.transaksi.updateOne(
  { id_transaksi: 9999 },
  { $set: { status_validasi: "Valid", total_nilai: NumberDecimal("45000") } }
)

db.detail_transaksi.updateOne(
  { id_transaksi: 9999, no_item: 1 },
  { $set: { jumlah: 3, subtotal: NumberDecimal("45000") } }
)

//delete
db.detail_transaksi.deleteOne({ id_transaksi: 9999, no_item: 1 })

db.transaksi.deleteOne({ id_transaksi: 9999 })
