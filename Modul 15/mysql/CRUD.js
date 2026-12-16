// Insert/Create
db.transaksi.insertOne({
    id_transaksi: 9999,
    tanggal_transaksi:"2026-12-01",
    waktu_transkisi:"15:30:00",
    keterangan:"Tes CRUD",
    status_validasi:"Pending",
    id_pengguna: 1,
    total_nilai: NumberDecimal("30000"),
    jenis_transksi: "Penjualan",
});

// Read
db.transaksi.find({id_transaksi: 1})

// Update
db.transaksi.updateOne(
    { id_transaksi: 9999 },
    { $set: { status_validasi: "Selesai" } }
);


// Delete
db.transaksi.deleteOne({
    id_transaksi: 9999,
});
