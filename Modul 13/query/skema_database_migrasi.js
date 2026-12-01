// 1. INI HANYA SKEMA/STRUKTUR COLLECTION (DDL)
// SELENGKAPNYA CEK DI Modul 12/scripts/01_migrasi_data_latihan.js
// Sudah termasuk pembuatan collection "transaksi", "detail_transaksi" serta batasannya.

db.createCollection("detail_transaksi", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: [
        "id_transaksi",
        "no_item",
        "id_produk",
        "jenis_detail",
        "jumlah",
        "harga_satuan_actual",
        "diskon_item",
      ],
      properties: {
        id_transaksi: { bsonType: ["int", "long", "double"] },
        no_item: { bsonType: ["int", "long", "double"] },
        id_produk: { bsonType: ["int", "long", "double"] },

        // Penanda asal baris: PENJUALAN atau PEMBELIAN
        jenis_detail: { enum: ["PENJUALAN", "PEMBELIAN"] },

        // Field kondisional:
        // - PENJUALAN -> id_pelanggan wajib, id_pemasok tidak boleh ada
        // - PEMBELIAN -> id_pemasok wajib, id_pelanggan tidak boleh ada
        id_pelanggan: { bsonType: ["int", "long", "double"] },
        id_pemasok: { bsonType: ["int", "long", "double"] },

        jumlah: { bsonType: ["int", "long", "double"] },
        harga_satuan_actual: { bsonType: "decimal" },
        diskon_item: { bsonType: "decimal" },
        subtotal: { bsonType: "decimal" },
      },
    },
  },
  // Validasi kondisional tambahan (selain $jsonSchema)
  validationLevel: "strict",
  validationAction: "error",
});

// Validasi kondisional: pastikan hanya field pihak terkait yang terisi
db.runCommand({
  collMod: "detail_transaksi",
  validator: {
    $and: [
      {
        $jsonSchema: {
          bsonType: "object",
          required: [
            "id_transaksi",
            "no_item",
            "id_produk",
            "jenis_detail",
            "jumlah",
            "harga_satuan_actual",
            "diskon_item",
          ],
          properties: {
            id_transaksi: { bsonType: ["int", "long", "double"] },
            no_item: { bsonType: ["int", "long", "double"] },
            id_produk: { bsonType: ["int", "long", "double"] },
            jenis_detail: { enum: ["PENJUALAN", "PEMBELIAN"] },
            id_pelanggan: { bsonType: ["int", "long", "double"] },
            id_pemasok: { bsonType: ["int", "long", "double"] },
            jumlah: { bsonType: ["int", "long", "double"] },
            harga_satuan_actual: { bsonType: "decimal" },
            diskon_item: { bsonType: "decimal" },
            subtotal: { bsonType: "decimal" },
          },
        },
      },
      // Aturan PENJUALAN: wajib id_pelanggan, larang id_pemasok
      {
        $or: [
          {
            jenis_detail: "PENJUALAN",
            id_pelanggan: { $exists: true },
            id_pemasok: { $exists: false },
          },
          {
            jenis_detail: "PEMBELIAN",
            id_pemasok: { $exists: true },
            id_pelanggan: { $exists: false },
          },
        ],
      },
    ],
  },
  validationLevel: "strict",
  validationAction: "error",
});

// Indeks
// PRIMARY KEY gabungan (id_transaksi + no_item) tetap unik
db.detail_transaksi.createIndex(
  { id_transaksi: 1, no_item: 1 },
  { unique: true }
);

// Indeks pencarian umum
db.detail_transaksi.createIndex({ id_produk: 1 });
db.detail_transaksi.createIndex({ jenis_detail: 1 });

// Indeks kondisional (sparse) agar hanya terisi sesuai jenisnya
db.detail_transaksi.createIndex(
  { id_pelanggan: 1 },
  { partialFilterExpression: { jenis_detail: "PENJUALAN" } }
);
db.detail_transaksi.createIndex(
  { id_pemasok: 1 },
  { partialFilterExpression: { jenis_detail: "PEMBELIAN" } }
);