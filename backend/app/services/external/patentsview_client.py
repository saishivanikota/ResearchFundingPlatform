import json

import httpx
from fastapi import HTTPException, status

from app.core.config import settings

PATENTSVIEW_SEARCH_URL = "https://search.patentsview.org/api/v1/patent/"


def _normalize(patent: dict) -> dict:
    assignees = patent.get("assignees") or []
    inventors = patent.get("inventors") or []

    return {
        "title": patent.get("patent_title") or "Untitled",
        "assignee": assignees[0].get("assignee_organization") if assignees else None,
        "inventors": [
            f"{inv.get('inventor_name_first', '')} {inv.get('inventor_name_last', '')}".strip()
            for inv in inventors
        ],
        "filing_date": patent.get("patent_earliest_application_date"),
        "publication_date": patent.get("patent_date"),
        "patent_number": patent["patent_id"],
        "classification": (patent.get("cpc_current") or [{}])[0].get("cpc_group_id"),
        "technology_domain": (patent.get("cpc_current") or [{}])[0].get("cpc_group_title"),
        "citation_count": patent.get("patent_num_times_cited_by_us_patents", 0) or 0,
        "source": "patentsview",
        "url": f"https://patents.google.com/patent/US{patent['patent_id']}",
    }


def search_patents(query: str, limit: int = 10) -> list[dict]:
    if not settings.PATENTSVIEW_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=(
                "Patent search is not configured. Get a free API key at "
                "https://patentsview.org/apis/keyrequest and set PATENTSVIEW_API_KEY "
                "in backend/.env."
            ),
        )

    query_clause = {"_text_any": {"patent_title": query}}
    fields = [
        "patent_id",
        "patent_title",
        "patent_date",
        "patent_earliest_application_date",
        "patent_num_times_cited_by_us_patents",
        "assignees.assignee_organization",
        "inventors.inventor_name_first",
        "inventors.inventor_name_last",
        "cpc_current.cpc_group_id",
        "cpc_current.cpc_group_title",
    ]
    options = {"size": min(limit, 25)}
    params = {"q": json.dumps(query_clause), "f": json.dumps(fields), "o": json.dumps(options)}
    headers = {"X-Api-Key": settings.PATENTSVIEW_API_KEY}

    try:
        response = httpx.get(PATENTSVIEW_SEARCH_URL, params=params, headers=headers, timeout=15)
        response.raise_for_status()
    except httpx.HTTPStatusError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"PatentsView API error: {exc.response.status_code} {exc.response.text}",
        ) from exc
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Could not reach PatentsView API: {exc}",
        ) from exc

    patents = response.json().get("patents", [])
    return [_normalize(patent) for patent in patents]
