# ✨ Scraping Komentar PlayStore

> Tool Python ringan untuk mengambil review aplikasi Google Play Store dan menyimpannya ke JSON, JSONL, atau CSV.

<p align="left">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="CLI" src="https://img.shields.io/badge/Interface-CLI-111827?style=flat-square">
  <img alt="Output" src="https://img.shields.io/badge/Output-JSON%20%7C%20JSONL%20%7C%20CSV-16A34A?style=flat-square">
</p>

## Ringkasan

Scraping Komentar PlayStore membantu mengambil review berdasarkan App ID atau link Play Store. Cocok untuk riset pengguna, analisis feedback, dan pengumpulan data review secara cepat.

## Fitur

- Input App ID atau link Play Store.
- Default bahasa dan negara Indonesia (`id-ID`).
- Sortir review: terbaru, rating tertinggi, rating terendah, atau relevan.
- Filter rating 1 sampai 5.
- Output ke `.csv`, `.json`, atau `.jsonl`.
- Mode interaktif lewat `bash run.sh`.

## Mulai Cepat

```bash
bash run.sh
```

Isi target aplikasi, jumlah review, format output, dan lokasi file. Script akan menyiapkan `.venv` otomatis jika belum ada.

Contoh output default:

```text
reviews_com.whatsapp.csv
```

## Instalasi Manual

```bash
./install.sh
```

Atau jalankan langkah manual:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e '.[dev]'
```

## Penggunaan CLI

Ambil 100 review terbaru WhatsApp dalam bahasa Indonesia:

```bash
playstore-comments com.whatsapp \
  --count 100 \
  --lang id \
  --country id \
  --sort newest \
  --format csv \
  --output whatsapp_reviews.csv
```

Jalankan mode interaktif dari command installed:

```bash
playstore-comments-ui
```

Tanpa install editable:

```bash
python3 -m playstore_comment_scraper com.whatsapp --count 50 --output reviews.json
```

## Opsi CLI

```text
playstore-comments APP_ID_ATAU_LINK [--count N] [--lang LANG] [--country COUNTRY]
                                  [--sort newest|rating|lowest|relevance]
                                  [--score 1|2|3|4|5]
                                  [--format json|jsonl|csv]
                                  [--output PATH]
```

## Catatan

Tool ini memakai `google-play-scraper`. Gunakan secara wajar dan hindari request berlebihan ke Google Play.
