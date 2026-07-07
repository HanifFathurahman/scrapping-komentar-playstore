import csv
import json
from pathlib import Path

import pytest

from playstore_comment_scraper.cli import build_parser, main, parse_app_id
from playstore_comment_scraper.cli_ui import ask_int, default_output_path, print_help
from playstore_comment_scraper.exporters import write_reviews


def test_parser_requires_app_id():
    parser = build_parser()

    with pytest.raises(SystemExit):
        parser.parse_args([])


def test_parser_accepts_common_options():
    parser = build_parser()

    args = parser.parse_args([
        "com.example.app",
        "--count",
        "25",
        "--lang",
        "id",
        "--country",
        "id",
        "--sort",
        "newest",
        "--format",
        "csv",
        "--output",
        "reviews.csv",
    ])

    assert args.app_id == "com.example.app"
    assert args.count == 25
    assert args.lang == "id"
    assert args.country == "id"
    assert args.sort == "newest"
    assert args.format == "csv"
    assert args.output == Path("reviews.csv")


def test_parse_app_id_accepts_play_store_link():
    app_id = parse_app_id("https://play.google.com/store/apps/details?id=com.whatsapp&hl=id")

    assert app_id == "com.whatsapp"


def test_gui_default_output_path_uses_parsed_safe_app_id():
    output = default_output_path("https://play.google.com/store/apps/details?id=com.whatsapp&hl=id", "csv")

    assert output == Path("reviews_com.whatsapp.csv")


def test_ui_comment_count_is_limited_to_5000():
    answers = iter(["5001", "5000"])
    messages = []

    count = ask_int("Jumlah review", 100, input_func=lambda _prompt: next(answers), write=messages.append)

    assert count == 5000
    assert "  Nilai maksimal 5000." in messages


def test_ui_help_points_to_bash_run_prompt_ui():
    messages = []

    print_help(messages.append)

    assert "  bash run.sh" in messages
    assert "  ./ui.sh" not in messages


def test_main_sends_app_id_from_play_store_link_to_fetcher(tmp_path):
    output = tmp_path / "reviews.json"

    def fake_fetcher(**kwargs):
        assert kwargs["app_id"] == "com.whatsapp"
        return []

    exit_code = main(
        [
            "https://play.google.com/store/apps/details?id=com.whatsapp&hl=id&gl=ID",
            "--output",
            str(output),
        ],
        fetcher=fake_fetcher,
    )

    assert exit_code == 0


def test_write_reviews_jsonl(tmp_path):
    output = tmp_path / "reviews.jsonl"
    reviews = [
        {"userName": "A", "score": 5, "content": "Bagus", "at": "2026-01-02T03:04:05"},
        {"userName": "B", "score": 1, "content": "Kurang", "at": "2026-01-03T03:04:05"},
    ]

    write_reviews(reviews, output, "jsonl")

    lines = output.read_text(encoding="utf-8").splitlines()
    assert [json.loads(line)["content"] for line in lines] == ["Bagus", "Kurang"]


def test_write_reviews_csv(tmp_path):
    output = tmp_path / "reviews.csv"
    reviews = [
        {"reviewId": "r1", "userName": "A", "score": 5, "content": "Bagus\nsekali", "at": "2026-01-02T03:04:05"},
    ]

    write_reviews(reviews, output, "csv")

    rows = list(csv.DictReader(output.open(encoding="utf-8-sig")))
    assert rows[0]["ID Review"] == "r1"
    assert rows[0]["Komentar"] == "Bagus sekali"
    assert rows[0]["Rating"] == "5"


def test_main_writes_reviews_from_injected_fetcher(tmp_path, capsys):
    output = tmp_path / "reviews.json"

    def fake_fetcher(**kwargs):
        assert kwargs["app_id"] == "com.example.app"
        assert kwargs["count"] == 2
        return [
            {"userName": "A", "score": 5, "content": "Mantap", "at": "2026-01-02T03:04:05"},
            {"userName": "B", "score": 4, "content": "Oke", "at": "2026-01-03T03:04:05"},
        ]

    exit_code = main(["com.example.app", "--count", "2", "--output", str(output)], fetcher=fake_fetcher)

    assert exit_code == 0
    data = json.loads(output.read_text(encoding="utf-8"))
    assert [item["content"] for item in data] == ["Mantap", "Oke"]
    assert "Berhasil menyimpan 2 review" in capsys.readouterr().out
