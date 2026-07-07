from __future__ import annotations

from typing import Any

from google_play_scraper import Sort, reviews

SORT_MAP = {
    "newest": Sort.NEWEST,
    "rating": Sort.RATING,
    "lowest": Sort.RATING,
    "relevance": Sort.MOST_RELEVANT,
}


def fetch_reviews(
    app_id: str,
    count: int = 100,
    lang: str = "id",
    country: str = "id",
    sort: str = "newest",
    filter_score_with: int | None = None,
) -> list[dict[str, Any]]:
    if count < 1:
        raise ValueError("count harus lebih dari 0")

    sort_value = SORT_MAP[sort]
    result, _continuation_token = reviews(
        app_id,
        lang=lang,
        country=country,
        sort=sort_value,
        count=count,
        filter_score_with=filter_score_with,
    )

    if sort == "lowest":
        result = sorted(result, key=lambda item: item.get("score", 0))

    return result
