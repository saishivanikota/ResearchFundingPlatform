from datetime import datetime

import httpx

OPENALEX_WORKS_URL = "https://api.openalex.org/works"


def _reconstruct_abstract(inverted_index: dict[str, list[int]] | None) -> str | None:
    if not inverted_index:
        return None
    positions: list[tuple[int, str]] = []
    for word, idxs in inverted_index.items():
        for idx in idxs:
            positions.append((idx, word))
    positions.sort(key=lambda p: p[0])
    return " ".join(word for _, word in positions)


def _normalize(work: dict) -> dict:
    authors = [
        authorship["author"]["display_name"]
        for authorship in work.get("authorships", [])
        if authorship.get("author")
    ]
    venue = None
    primary_location = work.get("primary_location") or {}
    source = primary_location.get("source") or {}
    venue = source.get("display_name")

    return {
        "title": work.get("title") or work.get("display_name") or "Untitled",
        "authors": authors,
        "abstract": _reconstruct_abstract(work.get("abstract_inverted_index")),
        "publication_date": work.get("publication_date"),
        "venue": venue,
        "doi": work.get("doi"),
        "source": "openalex",
        "external_id": work["id"],
        "citation_count": work.get("cited_by_count", 0),
        "url": primary_location.get("landing_page_url") or work.get("id"),
    }


def search_publications(query: str, limit: int = 10) -> list[dict]:
    params = {"search": query, "per-page": min(limit, 25)}
    response = httpx.get(OPENALEX_WORKS_URL, params=params, timeout=15)
    response.raise_for_status()
    results = response.json().get("results", [])
    return [_normalize(work) for work in results]
