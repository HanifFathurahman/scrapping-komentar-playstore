#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

usage() {
  cat <<'EOF'
Ulasin Play

Cara menjalankan:
  bash run.sh

Ambil review Google Play lewat panduan ringkas Ulasin Play.
Isi App ID atau link Play Store, jumlah komentar, format output, dan opsi lainnya.

Jumlah komentar:
  1 sampai 5000

Default:
  JUMLAH = 100
  FORMAT = csv
  OUTPUT = reviews_<app_id>.<format>

Script ini otomatis membuat .venv dan install dependency kalau belum ada.
EOF
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  usage
  exit 0
fi

if [[ $# -gt 0 ]]; then
  echo "Ulasin Play dijalankan tanpa argumen. Jalankan: bash run.sh" >&2
  echo "" >&2
  usage >&2
  exit 2
fi

if [[ ! -x .venv/bin/playstore-comments-ui ]]; then
  echo "Menyiapkan environment..."
  python3 -m venv .venv
  . .venv/bin/activate
  pip install -e .
else
  . .venv/bin/activate
fi

playstore-comments-ui
