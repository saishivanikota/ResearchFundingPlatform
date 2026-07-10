from datetime import datetime

from sqlalchemy import ARRAY, Column, Date, DateTime, Integer, String
from sqlalchemy.orm import relationship

from app.database.database import Base
from app.models.associations import profile_patents


class Patent(Base):
    __tablename__ = "patents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    assignee = Column(String(255), nullable=True)
    inventors = Column(ARRAY(String), default=list, nullable=False)
    filing_date = Column(Date, nullable=True)
    publication_date = Column(Date, nullable=True)
    patent_number = Column(String(100), unique=True, nullable=False, index=True)
    classification = Column(String(100), nullable=True)
    technology_domain = Column(String(255), nullable=True)
    citation_count = Column(Integer, default=0)
    source = Column(String(50), nullable=False, default="patentsview")
    url = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    profiles = relationship("ResearchProfile", secondary=profile_patents, back_populates="patents")
