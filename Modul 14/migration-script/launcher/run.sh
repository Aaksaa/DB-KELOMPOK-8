#!/usr/bin/env bash
# Sengaja kami tulis, ini merupakan script automatisasi untuk menjalankan migrasi database pada bash. 

set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
MIGRATION_DIR="$(dirname -- "$SCRIPT_DIR")"
VENV="$MIGRATION_DIR/.venv"

PYTHON_BIN="${PYTHON_BIN:-python3}"
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  PYTHON_BIN="python"
fi

if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  echo "[launcher] Python 3 tidak ditemukan. Pastikan Python 3 sudah terpasang."
  exit 1
fi

if [[ ! -x "$VENV/bin/python" ]]; then
  echo "[launcher] Membuat virtual environment..."
  "$PYTHON_BIN" -m venv "$VENV" || {
    echo "[launcher] Gagal membuat virtual environment."
    exit 1
  }
fi

echo "[launcher] Memasang dependensi dari requirements.txt..."
"$VENV/bin/python" -m pip install --quiet --disable-pip-version-check -r "$MIGRATION_DIR/requirements.txt" || {
  echo "[launcher] Gagal memasang dependensi."
  exit 1
}

echo "[launcher] Menjalankan migrasi.py..."
cd "$MIGRATION_DIR"
exec "$VENV/bin/python" migrasi.py "$@"
