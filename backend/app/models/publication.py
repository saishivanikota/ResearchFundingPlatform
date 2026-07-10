from datetime import datetime

from sqlalchemy import ARRAY, Column, Date, DateTime, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database.database import Base
from app.models.associations import profile_publications


class Publication(Base):
    __tablename__ = "publications"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    authors = Column(ARRAY(String), default=list, nullable=False)
    abstract = Column(Text, nullable=True)
    publication_date = Column(Date, nullable=True)
    venue = Column(String(255), nullable=True)
    doi = Column(String(255), nullable=True)
    source = Column(String(50), nullable=False, default="openalex")
    external_id = Column(String(255), unique=True, nullable=False, index=True)
    citation_count = Column(Integer, default=0)
    url = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    profiles = relationship("ResearchProfile", secondary=profile_publications, back_populates="publications")
