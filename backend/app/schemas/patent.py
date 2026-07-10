from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class PatentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    assignee: str | None = None
    inventors: list[str]
    filing_date: date | None = None
    publication_date: date | None = None
    patent_number: str
    classification: str | None = None
    technology_domain: str | None = None
    citation_count: int
    source: str
    url: str | None = None
    created_at: datetime
