from __future__ import annotations

import csv
import json
import re
from datetime import date, datetime
from pathlib import Path
from typing import Any, Iterable

DEFAULT_FIELDS = [
    "reviewId",
    "userName",
    "userImage",
    "content",
    "score",
    "thumbsUpCount",
    "reviewCreatedVersion",
    "at",
    "replyContent",
    "repliedAt",
    "appVersion",
]

CSV_HEADER_LABELS = {
    "reviewId": "ID Review",
    "userName": "Nama Pengguna",
    "userImage": "Foto Pengguna",
    "content": "Komentar",
    "score": "Rating",
    "thumbsUpCount": "Jumlah Like",
    "reviewCreatedVersion": "Versi Saat Review",
    "at": "Tanggal Review",
    "replyContent": "Balasan Developer",
    "repliedAt": "Tanggal Balasan",
    "appVersion": "Versi Aplikasi",
}

_WHITESPACE_RE = re.compile(r"\s+")


def normalize_value(value: Any) -> Any:
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    return value


def normalize_review(review: dict[str, Any]) -> dict[str, Any]:
    return {key: normalize_value(value) for key, value in review.items()}


def format_csv_value(value: Any) -> str:
    if value is None:
        return ""
    return _WHITESPACE_RE.sub(" ", str(value)).strip()


def format_csv_review(review: dict[str, Any], fieldnames: list[str]) -> dict[str, str]:
    return {CSV_HEADER_LABELS.get(key, key): format_csv_value(review.get(key, "")) for key in fieldnames}


def write_reviews(reviews: Iterable[dict[str, Any]], output: Path, output_format: str) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    normalized = [normalize_review(review) for review in reviews]

    if output_format == "json":
        output.write_text(json.dumps(normalized, ensure_ascii=False, indent=2), encoding="utf-8")
        return

    if output_format == "jsonl":
        lines = [json.dumps(review, ensure_ascii=False) for review in normalized]
        output.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
        return

    if output_format == "csv":
        fieldnames = list(DEFAULT_FIELDS)
        extra_fields = sorted({key for review in normalized for key in review if key not in fieldnames})
        fieldnames.extend(extra_fields)
        header_labels = [CSV_HEADER_LABELS.get(field, field) for field in fieldnames]
        rows = [format_csv_review(review, fieldnames) for review in normalized]
        with output.open("w", encoding="utf-8-sig", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=header_labels, extrasaction="ignore", lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        return

    raise ValueError(f"Format output tidak didukung: {output_format}")
