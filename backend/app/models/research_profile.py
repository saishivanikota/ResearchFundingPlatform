from datetime import datetime

from sqlalchemy import ARRAY, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database.database import Base
from app.models.associations import profile_patents, profile_publications


class ResearchProfile(Base):
    __tablename__ = "research_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)

    organization_name = Column(String(255), nullable=True)
    organization_type = Column(String(100), nullable=True)
    bio = Column(Text, nullable=True)

    research_domains = Column(ARRAY(String), default=list, nullable=False)
    keywords = Column(ARRAY(String), default=list, nullable=False)
    technology_areas = Column(ARRAY(String), default=list, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="research_profile")
    publications = relationship("Publication", secondary=profile_publications, back_populates="profiles")
    patents = relationship("Patent", secondary=profile_patents, back_populates="profiles")
