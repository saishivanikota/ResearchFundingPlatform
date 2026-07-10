from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.schemas.patent import PatentOut
from app.schemas.publication import PublicationOut


class ResearchProfileBase(BaseModel):
    organization_name: str | None = None
    organization_type: str | None = None
    bio: str | None = None
    research_domains: list[str] = []
    keywords: list[str] = []
    technology_areas: list[str] = []


class ResearchProfileCreate(ResearchProfileBase):
    pass


class ResearchProfileUpdate(ResearchProfileBase):
    pass


class ResearchProfileOut(ResearchProfileBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    publications: list[PublicationOut] = []
    patents: list[PatentOut] = []
    created_at: datetime
    updated_at: datetime
