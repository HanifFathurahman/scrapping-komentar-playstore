from __future__ import annotations

import argparse
from pathlib import Path
from typing import Callable
from urllib.parse import parse_qs, urlparse

from .exporters import write_reviews
from .scraper import fetch_reviews

Fetcher = Callable[..., list[dict]]


def parse_app_id(value: str) -> str:
    parsed = urlparse(value)
    if parsed.scheme and parsed.netloc:
        query = parse_qs(parsed.query)
        app_ids = query.get("id")
        if app_ids and app_ids[0]:
            return app_ids[0]
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="playstore-comments",
        description="Scraping komentar/review aplikasi Google Play Store ke JSON, JSONL, atau CSV.",
    )
    parser.add_argument("app_id", help="Package/app id atau link Play Store, contoh: com.whatsapp")
    parser.add_argument("--count", type=int, default=100, help="Jumlah review yang diambil (default: 100)")
    parser.add_argument("--lang", default="id", help="Kode bahasa review (default: id)")
    parser.add_argument("--country", default="id", help="Kode negara Play Store (default: id)")
    parser.add_argument(
        "--sort",
        choices=["newest", "rating", "lowest", "relevance"],
        default="newest",
        help="Urutan review (default: newest)",
    )
    parser.add_argument(
        "--score",
        type=int,
        choices=[1, 2, 3, 4, 5],
        default=None,
        help="Filter hanya rating tertentu, 1 sampai 5",
    )
    parser.add_argument(
        "--format",
        choices=["json", "jsonl", "csv"],
        default="json",
        help="Format file output (default: json)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("playstore_reviews.json"),
        help="Path file output (default: playstore_reviews.json)",
    )
    return parser


def main(argv: list[str] | None = None, fetcher: Fetcher = fetch_reviews) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    reviews = fetcher(
        app_id=parse_app_id(args.app_id),
        count=args.count,
        lang=args.lang,
        country=args.country,
        sort=args.sort,
        filter_score_with=args.score,
    )
    write_reviews(reviews, args.output, args.format)
    print(f"Berhasil menyimpan {len(reviews)} review ke {args.output}")
    return 0
