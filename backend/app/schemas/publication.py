from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class PublicationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    authors: list[str]
    abstract: str | None = None
    publication_date: date | None = None
    venue: str | None = None
    doi: str | None = None
    source: str
    external_id: str
    citation_count: int
    url: str | None = None
    created_at: datetime
