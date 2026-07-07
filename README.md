# Scraping Komentar PlayStore

Tool Python untuk mengambil komentar/review aplikasi dari Google Play Store dan menyimpannya ke JSON, JSONL, atau CSV.

Scraping Komentar PlayStore memberi panduan ringkas supaya pemakaian lebih mudah tanpa perlu mengingat command panjang.

## Fitur

- Scraping review berdasarkan package/app id atau link Play Store, contoh `com.whatsapp` atau `https://play.google.com/store/apps/details?id=com.whatsapp`.
- Opsi bahasa dan negara, cocok untuk komentar Indonesia: `--lang id --country id`.
- Sortir review: terbaru, rating tertinggi, rating terendah, atau paling relevan.
- Output ke `.json`, `.jsonl`, atau `.csv`.
- Bisa batasi jumlah komentar dengan `--count`.

## Cara pakai

Jalankan Scraping Komentar PlayStore:

```bash
bash run.sh
```

Isi App ID atau link Play Store, pilih jumlah review sampai maksimal 5000 komentar, format output, lalu tekan Enter.

Default-nya mengambil 100 komentar terbaru bahasa Indonesia ke file CSV:

```text
reviews_com.whatsapp.csv
```

Script `run.sh` otomatis membuat `.venv` dan install dependency kalau belum ada.

## Instalasi manual

Kalau mau install manual:

```bash
./install.sh
```

Atau:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e '.[dev]'
```

## Cara pakai CLI lengkap

Ambil 100 komentar terbaru aplikasi WhatsApp dalam bahasa Indonesia:

```bash
playstore-comments 'https://play.google.com/store/apps/details?id=com.whatsapp' --count 100 --lang id --country id --sort newest --output whatsapp_reviews.csv --format csv
```

Output JSON default:

```bash
playstore-comments com.whatsapp --count 50 --output reviews.json
```

Jalankan Scraping Komentar PlayStore dari command installed:

```bash
playstore-comments-ui
```

Tanpa install editable, jalankan sebagai module:

```bash
python3 -m playstore_comment_scraper com.whatsapp --count 50 --output reviews.json
```

## Opsi CLI

```text
playstore-comments APP_ID_ATAU_LINK_PLAY_STORE [--count N] [--lang LANG] [--country COUNTRY]
                         [--sort newest|rating|lowest|relevance]
                         [--score 1|2|3|4|5]
                         [--format json|jsonl|csv] [--output PATH]
```

## Catatan

Tool ini memakai library `google-play-scraper`. Gunakan secara wajar, patuhi Terms of Service Google Play, dan jangan mengirim request berlebihan.
