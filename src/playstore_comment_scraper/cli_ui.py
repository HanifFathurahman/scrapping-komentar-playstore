from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from .cli import parse_app_id
from .exporters import write_reviews
from .scraper import fetch_reviews

Fetcher = Callable[..., list[dict[str, Any]]]
Input = Callable[[str], str]
Output = Callable[[str], None]

SORT_OPTIONS = ("newest", "rating", "lowest", "relevance")
FORMAT_OPTIONS = ("csv", "json", "jsonl")
MAX_COMMENT_COUNT = 5000
APP_NAME = "Scraping Komentar PlayStore"


@dataclass(frozen=True)
class ScrapeConfig:
    app_id: str
    count: int
    lang: str
    country: str
    sort: str
    score: int | None
    output_format: str
    output: Path


def default_output_path(app_id_or_url: str, output_format: str) -> Path:
    app_id = parse_app_id(app_id_or_url.strip()) or "reviews"
    safe_app_id = "".join(char if char.isalnum() or char in "_.-" else "_" for char in app_id)
    return Path(f"reviews_{safe_app_id}.{output_format}")


def print_help(write: Output = print) -> None:
    write(APP_NAME)
    write("")
    write("Jalankan:")
    write("  bash run.sh")
    write("  playstore-comments-ui")
    write("")
    write(f"Ambil review Google Play dengan panduan ringkas, maksimal {MAX_COMMENT_COUNT} komentar.")


def print_banner(write: Output = print) -> None:
    write("╭──────────────────────────────────────────────╮")
    write("│        Scraping Komentar PlayStore           │")
    write("│      Ambil review Play Store dengan rapi     │")
    write("╰──────────────────────────────────────────────╯")
    write("")


def ask_text(label: str, default: str, input_func: Input = input) -> str:
    answer = input_func(f"› {label} [{default}]: ").strip()
    return answer or default


def ask_int(
    label: str,
    default: int,
    input_func: Input = input,
    write: Output = print,
    max_value: int | None = MAX_COMMENT_COUNT,
) -> int:
    while True:
        answer = input_func(f"› {label} [{default}]: ").strip()
        if not answer:
            return default
        try:
            value = int(answer)
        except ValueError:
            write("  Masukkan angka yang valid.")
            continue
        if value < 1:
            write("  Nilai minimal 1.")
            continue
        if max_value is not None and value > max_value:
            write(f"  Nilai maksimal {max_value}.")
            continue
        return value


def ask_choice(label: str, options: tuple[str, ...], default: str, input_func: Input = input, write: Output = print) -> str:
    default_index = options.index(default) + 1
    write(f"› {label}:")
    for index, option in enumerate(options, start=1):
        marker = "✓" if option == default else " "
        write(f"  {index}. {option:<9} {marker}")

    while True:
        answer = input_func(f"  Pilih nomor [{default_index}]: ").strip()
        if not answer:
            return default
        if answer in options:
            return answer
        try:
            selected = int(answer)
        except ValueError:
            write("  Pilih pakai nomor atau nama opsi.")
            continue
        if 1 <= selected <= len(options):
            return options[selected - 1]
        write("  Nomor pilihan tidak tersedia.")


def ask_score(input_func: Input = input, write: Output = print) -> int | None:
    answer = input_func("› Filter rating 1-5, kosongkan untuk semua [semua]: ").strip()
    if not answer:
        return None
    while answer not in {"1", "2", "3", "4", "5"}:
        write("  Rating harus 1, 2, 3, 4, atau 5.")
        answer = input_func("› Filter rating 1-5, kosongkan untuk semua [semua]: ").strip()
        if not answer:
            return None
    return int(answer)


def ask_confirm(input_func: Input = input) -> bool:
    answer = input_func("› Mulai ambil review sekarang? [Y/n]: ").strip().lower()
    return answer in {"", "y", "yes", "ya"}


def collect_config(input_func: Input = input, write: Output = print) -> ScrapeConfig | None:
    print_banner(write)
    write("Target")
    write("──────")
    raw_app_id = ask_text("App ID / link Play Store", "com.whatsapp", input_func)

    write("")
    write("Output")
    write("──────")
    output_format = ask_choice("Format output", FORMAT_OPTIONS, "csv", input_func, write)
    default_output = default_output_path(raw_app_id, output_format)

    write("")
    write("Filter")
    write("──────")
    config = ScrapeConfig(
        app_id=parse_app_id(raw_app_id),
        count=ask_int("Jumlah review", 100, input_func, write),
        lang=ask_text("Bahasa", "id", input_func),
        country=ask_text("Negara", "id", input_func),
        sort=ask_choice("Urutan review", SORT_OPTIONS, "newest", input_func, write),
        score=ask_score(input_func, write),
        output_format=output_format,
        output=Path(ask_text("File output", str(default_output), input_func)),
    )

    write("")
    write("╭─ Ringkasan")
    write(f"│ App ID : {config.app_id}")
    write(f"│ Jumlah : {config.count}")
    write(f"│ Locale : {config.lang}-{config.country}")
    write(f"│ Urutan : {config.sort}")
    write(f"│ Rating : {config.score if config.score else 'semua'}")
    write(f"│ Output : {config.output} ({config.output_format})")
    write("╰───────────")
    write("")

    if not ask_confirm(input_func):
        write("Dibatalkan.")
        return None
    return config


def run_cli_ui(
    fetcher: Fetcher = fetch_reviews,
    input_func: Input = input,
    write: Output = print,
) -> int:
    config = collect_config(input_func, write)
    if config is None:
        return 1

    write("")
    write(f"⏳ {APP_NAME} mengambil {config.count} review dari {config.app_id}...")
    reviews = fetcher(
        app_id=config.app_id,
        count=config.count,
        lang=config.lang,
        country=config.country,
        sort=config.sort,
        filter_score_with=config.score,
    )
    write_reviews(reviews, config.output, config.output_format)
    write(f"✅ Selesai. {len(reviews)} review tersimpan di {config.output}")
    return 0


def main() -> int:
    if any(arg in {"-h", "--help"} for arg in sys.argv[1:]):
        print_help()
        return 0
    return run_cli_ui()
