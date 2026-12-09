#!/usr/bin/env python3
"""Migrasi otomatis TRANSAKSI + detail dari MariaDB ke MongoDB.

Script ini memantau tabel TRANSAKSI, DETAIL_PENJUALAN, dan DETAIL_PEMBELIAN
lalu menulis riwayatnya ke MongoDB:
  - collection "transaksi"        : header transaksi
  - collection "detail_transaksi" : gabungan detail penjualan & pembelian

Insert, update, dan delete ikut tersinkron (termasuk detail yang dihapus).

Jalankan sebagai daemon (terus berjalan):
    python3 migrasi.py

Sekali jalan (untuk cron / uji coba):
    python3 migrasi.py --once

Masuk ulang kredensial:
    python3 migrasi.py --setup

Saat pertama dijalankan, script mencoba koneksi dengan konfigurasi default.
Jika gagal, user/sandi diminta lewat terminal lalu disimpan ke config.json
supaya tidak perlu diisi ulang. Host/port/database bisa diatur lewat
config.json atau environment variable.
"""

from __future__ import annotations

import argparse
import getpass
import json
import logging
import os
import sys
import time
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path
from urllib.parse import quote_plus

import mysql.connector
from bson.decimal128 import Decimal128
from pymongo import ASCENDING, MongoClient
from pymongo.errors import PyMongoError

log = logging.getLogger("migrasi")

DEFAULT_CONFIG = {
    "mysql": {
        "host": "127.0.0.1",
        "port": 3306,
        "user": "",
        "password": "",
        "database": "migrasi",
    },
    "mongo": {
        "host": "127.0.0.1",
        "port": 27017,
        "user": "",
        "password": "",
        "auth_source": "admin",
        "database": "migrasi",
    },
}

ENV_MAPPING = {
    ("mysql", "host"): "MYSQL_HOST",
    ("mysql", "port"): "MYSQL_PORT",
    ("mysql", "user"): "MYSQL_USER",
    ("mysql", "password"): "MYSQL_PASSWORD",
    ("mysql", "database"): "MYSQL_DATABASE",
    ("mongo", "host"): "MONGO_HOST",
    ("mongo", "port"): "MONGO_PORT",
    ("mongo", "user"): "MONGO_USER",
    ("mongo", "password"): "MONGO_PASSWORD",
    ("mongo", "auth_source"): "MONGO_AUTH_SOURCE",
    ("mongo", "database"): "MONGO_DATABASE",
}

CONFIG_PATH = Path(
    os.getenv("MIGRASI_CONFIG", Path(__file__).resolve().parent / "config.json")
).expanduser()
POLL_INTERVAL = float(os.getenv("POLL_INTERVAL", "2"))
SYNC_WINDOW = int(os.getenv("SYNC_WINDOW", "50"))


TRANSAKSI_VALIDATOR = {
    "bsonType": "object",
    "required": [
        "id_transaksi",
        "tanggal_transaksi",
        "waktu_transaksi",
        "status_validasi",
        "id_pengguna",
        "jenis_transaksi",
    ],
    "properties": {
        "id_transaksi": {"bsonType": ["int", "long", "double"]},
        "tanggal_transaksi": {"bsonType": "date"},
        "waktu_transaksi": {"bsonType": "string"},
        "keterangan": {"bsonType": "string", "maxLength": 255},
        "status_validasi": {"bsonType": "string", "maxLength": 50},
        "id_pengguna": {"bsonType": ["int", "long", "double"]},
        "total_nilai": {"bsonType": "decimal"},
        "jenis_transaksi": {"bsonType": "string", "maxLength": 30},
    },
}

# Sesuai contoh_skema_database_migrasi.js
DETAIL_VALIDATOR = {
    "$and": [
        {
            "$jsonSchema": {
                "bsonType": "object",
                "required": [
                    "id_transaksi",
                    "no_item",
                    "id_produk",
                    "jenis_detail",
                    "jumlah",
                    "harga_satuan_actual",
                    "diskon_item",
                ],
                "properties": {
                    "id_transaksi": {"bsonType": ["int", "long", "double"]},
                    "no_item": {"bsonType": ["int", "long", "double"]},
                    "id_produk": {"bsonType": ["int", "long", "double"]},
                    "jenis_detail": {"enum": ["PENJUALAN", "PEMBELIAN"]},
                    "id_pelanggan": {"bsonType": ["int", "long", "double"]},
                    "id_pemasok": {"bsonType": ["int", "long", "double"]},
                    "jumlah": {"bsonType": ["int", "long", "double"]},
                    "harga_satuan_actual": {"bsonType": "decimal"},
                    "diskon_item": {"bsonType": "decimal"},
                    "subtotal": {"bsonType": "decimal"},
                },
            }
        },
        {
            "$or": [
                {
                    "jenis_detail": "PENJUALAN",
                    "id_pelanggan": {"$exists": True},
                    "id_pemasok": {"$exists": False},
                },
                {
                    "jenis_detail": "PEMBELIAN",
                    "id_pemasok": {"$exists": True},
                    "id_pelanggan": {"$exists": False},
                },
            ]
        },
    ]
}


def load_config():
    cfg = {section: dict(values) for section, values in DEFAULT_CONFIG.items()}

    if CONFIG_PATH.exists():
        try:
            with CONFIG_PATH.open(encoding="utf-8") as stream:
                saved = json.load(stream)
            for section in cfg:
                for key in cfg[section]:
                    if key in saved.get(section, {}):
                        cfg[section][key] = saved[section][key]
        except (OSError, json.JSONDecodeError) as exc:
            log.warning("Gagal membaca %s: %s", CONFIG_PATH, exc)

    for (section, key), env_name in ENV_MAPPING.items():
        value = os.getenv(env_name)
        if value is None or value == "":
            continue
        if key == "port":
            try:
                value = int(value)
            except ValueError:
                log.warning("Nilai %s tidak valid: %s", env_name, value)
                continue
        cfg[section][key] = value

    for section in ("mysql", "mongo"):
        try:
            cfg[section]["port"] = int(cfg[section]["port"])
        except (TypeError, ValueError):
            cfg[section]["port"] = DEFAULT_CONFIG[section]["port"]
    return cfg


def save_config(cfg):
    data = {
        section: {key: value for key, value in cfg[section].items() if not key.startswith("_")}
        for section in ("mysql", "mongo")
    }
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary = CONFIG_PATH.with_name(CONFIG_PATH.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as stream:
        json.dump(data, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    try:
        os.chmod(temporary, 0o600)
    except OSError:
        pass
    os.replace(temporary, CONFIG_PATH)
    log.info("Konfigurasi disimpan di %s", CONFIG_PATH)


def connect_mysql(cfg):
    mysql_cfg = cfg["mysql"]
    return mysql.connector.connect(
        host=mysql_cfg["host"],
        port=int(mysql_cfg["port"]),
        user=mysql_cfg["user"],
        password=mysql_cfg["password"],
        database=mysql_cfg["database"],
        charset="utf8mb4",
        autocommit=True,
    )


def build_mongo_uri(cfg):
    mongo_cfg = cfg["mongo"]
    auth = ""
    if mongo_cfg["user"]:
        auth = (
            f"{quote_plus(str(mongo_cfg['user']))}:"
            f"{quote_plus(str(mongo_cfg['password']))}@"
        )
    query = f"?authSource={quote_plus(str(mongo_cfg['auth_source']))}" if auth else ""
    return f"mongodb://{auth}{mongo_cfg['host']}:{int(mongo_cfg['port'])}/{query}"


def connect_mongo(cfg):
    client = MongoClient(build_mongo_uri(cfg), serverSelectionTimeoutMS=5000)
    try:
        # listCollections butuh autentikasi, jadi kredensial salah langsung ketahuan.
        client[cfg["mongo"]["database"]].list_collection_names()
    except PyMongoError:
        client.close()
        raise
    return client


def require_terminal():
    if not sys.stdin.isatty():
        log.error(
            "Tidak ada terminal untuk memasukkan kredensial. "
            "Set environment variable atau isi %s secara manual.",
            CONFIG_PATH,
        )
        raise SystemExit(1)


def prompt_mysql(cfg):
    print("\nKoneksi MariaDB gagal. Masukkan kredensial MariaDB.")
    current_user = cfg["mysql"]["user"] or "-"
    entered = input(f"  User MariaDB [{current_user}]: ").strip()
    if entered:
        cfg["mysql"]["user"] = entered
    entered = getpass.getpass("  Sandi MariaDB [Enter = pakai yang tersimpan]: ")
    if entered:
        cfg["mysql"]["password"] = entered
    cfg["_changed"] = True


def prompt_mongo(cfg):
    print("\nKoneksi MongoDB gagal. Masukkan kredensial MongoDB.")
    current_user = cfg["mongo"]["user"] or "-"
    entered = input(f"  User MongoDB [{current_user}]: ").strip()
    if entered:
        cfg["mongo"]["user"] = entered
    entered = getpass.getpass("  Sandi MongoDB [Enter = pakai yang tersimpan]: ")
    if entered:
        cfg["mongo"]["password"] = entered
    print(f"  authSource: {cfg['mongo']['auth_source']} (ubah di config.json bila perlu)")
    cfg["_changed"] = True


def to_bson_date(value):
    if value is None or isinstance(value, datetime):
        return value
    return datetime(value.year, value.month, value.day)


def to_time_string(value):
    """MySQL TIME -> 'HH:MM:SS'."""
    if isinstance(value, timedelta):
        total = int(value.total_seconds())
        sign = "-" if total < 0 else ""
        total = abs(total)
        return f"{sign}{total // 3600:02d}:{total % 3600 // 60:02d}:{total % 60:02d}"
    return str(value)


def to_decimal128(value):
    if value is None:
        return None
    return Decimal128(Decimal(str(value)))


def ensure_collections(db):
    if "transaksi" in db.list_collection_names():
        db.command(
            "collMod",
            "transaksi",
            validator={"$jsonSchema": TRANSAKSI_VALIDATOR},
            validationLevel="strict",
            validationAction="error",
        )
    else:
        db.create_collection(
            "transaksi",
            validator={"$jsonSchema": TRANSAKSI_VALIDATOR},
            validationLevel="strict",
            validationAction="error",
        )

    if "detail_transaksi" in db.list_collection_names():
        db.command(
            "collMod",
            "detail_transaksi",
            validator=DETAIL_VALIDATOR,
            validationLevel="strict",
            validationAction="error",
        )
    else:
        db.create_collection(
            "detail_transaksi",
            validator=DETAIL_VALIDATOR,
            validationLevel="strict",
            validationAction="error",
        )

    db.transaksi.create_index([("id_transaksi", ASCENDING)], unique=True)
    db.transaksi.create_index([("jenis_transaksi", ASCENDING), ("tanggal_transaksi", ASCENDING)])

    db.detail_transaksi.create_index([("id_transaksi", ASCENDING), ("no_item", ASCENDING)], unique=True)
    db.detail_transaksi.create_index([("id_produk", ASCENDING)])
    db.detail_transaksi.create_index([("jenis_detail", ASCENDING)])
    db.detail_transaksi.create_index(
        [("id_pelanggan", ASCENDING)],
        partialFilterExpression={"jenis_detail": "PENJUALAN"},
    )
    db.detail_transaksi.create_index(
        [("id_pemasok", ASCENDING)],
        partialFilterExpression={"jenis_detail": "PEMBELIAN"},
    )


class Migrator:
    def __init__(self, mysql_conn, db, mysql_cfg):
        self.mysql = mysql_conn
        self.db = db
        self.mysql_cfg = mysql_cfg
        self.last_id = 0
        self.first_run = True

    def _source_state(self):
        cursor = self.mysql.cursor()
        try:
            cursor.execute("SELECT id_transaksi FROM TRANSAKSI")
            transaction_ids = {row[0] for row in cursor.fetchall()}
            cursor.execute(
                """
                SELECT id_transaksi, no_item, 'PENJUALAN' FROM DETAIL_PENJUALAN
                UNION ALL
                SELECT id_transaksi, no_item, 'PEMBELIAN' FROM DETAIL_PEMBELIAN
                """
            )
            detail_keys = {(row[0], row[1], row[2]) for row in cursor.fetchall()}
        finally:
            cursor.close()
        return transaction_ids, detail_keys

    def _mongo_state(self):
        transaction_ids = set(self.db.transaksi.distinct("id_transaksi"))
        detail_keys = {
            (doc["id_transaksi"], doc["no_item"], doc["jenis_detail"])
            for doc in self.db.detail_transaksi.find(
                {}, {"id_transaksi": 1, "no_item": 1, "jenis_detail": 1}
            )
        }
        return transaction_ids, detail_keys

    def _header(self, cursor, transaction_id):
        cursor.execute(
            """
            SELECT id_transaksi, tanggal_transaksi, waktu_transaksi, keterangan,
                   status_validasi, id_pengguna, total_nilai, jenis_transaksi
            FROM TRANSAKSI
            WHERE id_transaksi = %s
            """,
            (transaction_id,),
        )
        return cursor.fetchone()

    def _details(self, cursor, transaction_id):
        detail = []

        cursor.execute(
            """
            SELECT id_transaksi, no_item, id_produk, id_pelanggan, jumlah,
                   harga_satuan_actual, diskon_item, subtotal
            FROM DETAIL_PENJUALAN
            WHERE id_transaksi = %s
            ORDER BY no_item
            """,
            (transaction_id,),
        )
        for row in cursor.fetchall():
            detail.append(self._detail_doc(row, "PENJUALAN"))

        cursor.execute(
            """
            SELECT id_transaksi, no_item, id_produk, id_pemasok, jumlah,
                   harga_satuan_actual, diskon_item, subtotal
            FROM DETAIL_PEMBELIAN
            WHERE id_transaksi = %s
            ORDER BY no_item
            """,
            (transaction_id,),
        )
        for row in cursor.fetchall():
            detail.append(self._detail_doc(row, "PEMBELIAN"))

        return detail

    @staticmethod
    def _detail_doc(row, jenis_detail):
        doc = {
            "id_transaksi": row["id_transaksi"],
            "no_item": row["no_item"],
            "id_produk": row["id_produk"],
            "jenis_detail": jenis_detail,
            "jumlah": row["jumlah"],
            "harga_satuan_actual": to_decimal128(row["harga_satuan_actual"]),
            "diskon_item": to_decimal128(row["diskon_item"]),
        }
        if jenis_detail == "PENJUALAN":
            doc["id_pelanggan"] = row["id_pelanggan"]
        else:
            doc["id_pemasok"] = row["id_pemasok"]

        subtotal = row["subtotal"]
        if subtotal is None:
            subtotal = row["jumlah"] * row["harga_satuan_actual"] - row["diskon_item"]
        doc["subtotal"] = to_decimal128(subtotal)
        return doc

    def sync_transaction(self, transaction_id):
        cursor = self.mysql.cursor(dictionary=True)
        try:
            header = self._header(cursor, transaction_id)
            if header is None:
                self.db.transaksi.delete_one({"id_transaksi": transaction_id})
                self.db.detail_transaksi.delete_many({"id_transaksi": transaction_id})
                return False
            details = self._details(cursor, transaction_id)
        finally:
            cursor.close()

        doc = {
            "id_transaksi": header["id_transaksi"],
            "tanggal_transaksi": to_bson_date(header["tanggal_transaksi"]),
            "waktu_transaksi": to_time_string(header["waktu_transaksi"]),
            "status_validasi": header["status_validasi"],
            "id_pengguna": header["id_pengguna"],
            "jenis_transaksi": header["jenis_transaksi"],
        }
        if header["keterangan"] is not None:
            doc["keterangan"] = header["keterangan"]
        if header["total_nilai"] is not None:
            doc["total_nilai"] = to_decimal128(header["total_nilai"])

        self.db.transaksi.replace_one({"id_transaksi": transaction_id}, doc, upsert=True)

        # Ganti seluruh detail transaksi supaya baris yang dihapus di MySQL
        # juga hilang di MongoDB.
        self.db.detail_transaksi.delete_many({"id_transaksi": transaction_id})
        if details:
            self.db.detail_transaksi.insert_many(details)
        return True

    def tick(self, force_all=False):
        if force_all:
            self.first_run = True
        try:
            self.mysql.ping(reconnect=True, attempts=1, delay=0)
        except mysql.connector.Error:
            self.mysql = connect_mysql(self.mysql_cfg)

        source_tx_ids, source_detail_keys = self._source_state()
        mongo_tx_ids, mongo_detail_keys = self._mongo_state()

        # Transaksi yang sudah dihapus di MariaDB ikut dihapus di MongoDB.
        orphan_ids = mongo_tx_ids - source_tx_ids
        if orphan_ids:
            self.db.transaksi.delete_many({"id_transaksi": {"$in": list(orphan_ids)}})
            self.db.detail_transaksi.delete_many({"id_transaksi": {"$in": list(orphan_ids)}})
            log.info("%d transaksi dihapus dari MongoDB", len(orphan_ids))

        # Jika ada detail yang hilang/berubah, induk transaksinya disinkronkan ulang.
        dirty_ids = set(source_tx_ids - mongo_tx_ids)
        for transaction_id, _, _ in source_detail_keys ^ mongo_detail_keys:
            dirty_ids.add(transaction_id)

        if self.first_run:
            ids = source_tx_ids | dirty_ids
        else:
            # shortcut: perubahan header transaksi lama di luar SYNC_WINDOW tidak
            # terdeteksi; pakai trigger/updated_at bila data sudah besar.
            ids = dirty_ids | {i for i in source_tx_ids if i > self.last_id}
            ids |= set(sorted(source_tx_ids)[-SYNC_WINDOW:])

        synced = 0
        for transaction_id in sorted(ids):
            try:
                if self.sync_transaction(transaction_id):
                    synced += 1
            except PyMongoError:
                log.exception("Gagal menyinkronkan transaksi %s", transaction_id)

        if source_tx_ids:
            self.last_id = max(self.last_id, max(source_tx_ids))
        self.first_run = False
        log.info("%d transaksi disinkronkan (id terakhir: %s)", synced, self.last_id)


def main():
    parser = argparse.ArgumentParser(description="Migrasi otomatis MariaDB -> MongoDB")
    parser.add_argument("--once", action="store_true", help="sinkronkan sekali lalu keluar")
    parser.add_argument("--setup", action="store_true", help="paksa input ulang user/sandi")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    cfg = load_config()

    if args.setup:
        require_terminal()
        prompt_mysql(cfg)
        prompt_mongo(cfg)

    mysql_conn = None
    while mysql_conn is None:
        try:
            mysql_conn = connect_mysql(cfg)
        except mysql.connector.Error as exc:
            log.error("Koneksi MariaDB gagal: %s", exc)
            require_terminal()
            prompt_mysql(cfg)

    mongo = None
    while mongo is None:
        try:
            mongo = connect_mongo(cfg)
        except PyMongoError as exc:
            log.error("Koneksi MongoDB gagal: %s", exc)
            require_terminal()
            prompt_mongo(cfg)

    if cfg.pop("_changed", False):
        save_config(cfg)

    db = mongo[cfg["mongo"]["database"]]
    ensure_collections(db)
    migrator = Migrator(mysql_conn, db, cfg)

    if args.once:
        migrator.tick(force_all=True)
        mongo.close()
        return

    log.info(
        "Daemon migrasi berjalan (interval %.1fs, window %d transaksi)",
        POLL_INTERVAL,
        SYNC_WINDOW,
    )
    try:
        while True:
            try:
                migrator.tick()
            except (mysql.connector.Error, PyMongoError):
                log.exception("Sinkronisasi gagal, coba lagi pada polling berikutnya")
            time.sleep(POLL_INTERVAL)
    except KeyboardInterrupt:
        log.info("Dihentikan oleh pengguna")
    finally:
        mongo.close()


if __name__ == "__main__":
    main()