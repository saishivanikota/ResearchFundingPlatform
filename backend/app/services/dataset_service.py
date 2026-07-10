from datetime import date, datetime

from sqlalchemy.orm import Session

from app.models.patent import Patent
from app.models.publication import Publication
from app.models.research_profile import ResearchProfile


def _parse_date(value: str | None) -> date | None:
    if not value:
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return None


def upsert_publications(db: Session, profile: ResearchProfile, records: list[dict]) -> list[Publication]:
    saved: list[Publication] = []
    for record in records:
        publication = db.query(Publication).filter(Publication.external_id == record["external_id"]).first()
        if not publication:
            publication = Publication(
                title=record["title"],
                authors=record["authors"],
                abstract=record.get("abstract"),
                publication_date=_parse_date(record.get("publication_date")),
                venue=record.get("venue"),
                doi=record.get("doi"),
                source=record["source"],
                external_id=record["external_id"],
                citation_count=record.get("citation_count", 0),
                url=record.get("url"),
            )
            db.add(publication)
        if publication not in profile.publications:
            profile.publications.append(publication)
        saved.append(publication)
    db.commit()
    for publication in saved:
        db.refresh(publication)
    return saved


def upsert_patents(db: Session, profile: ResearchProfile, records: list[dict]) -> list[Patent]:
    saved: list[Patent] = []
    for record in records:
        patent = db.query(Patent).filter(Patent.patent_number == record["patent_number"]).first()
        if not patent:
            patent = Patent(
                title=record["title"],
                assignee=record.get("assignee"),
                inventors=record["inventors"],
                filing_date=_parse_date(record.get("filing_date")),
                publication_date=_parse_date(record.get("publication_date")),
                patent_number=record["patent_number"],
                classification=record.get("classification"),
                technology_domain=record.get("technology_domain"),
                citation_count=record.get("citation_count", 0),
                source=record["source"],
                url=record.get("url"),
            )
            db.add(patent)
        if patent not in profile.patents:
            profile.patents.append(patent)
        saved.append(patent)
    db.commit()
    for patent in saved:
        db.refresh(patent)
    return saved
