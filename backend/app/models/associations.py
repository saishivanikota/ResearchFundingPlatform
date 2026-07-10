from sqlalchemy import Column, ForeignKey, Integer, Table

from app.database.database import Base

profile_publications = Table(
    "profile_publications",
    Base.metadata,
    Column("profile_id", Integer, ForeignKey("research_profiles.id", ondelete="CASCADE"), primary_key=True),
    Column("publication_id", Integer, ForeignKey("publications.id", ondelete="CASCADE"), primary_key=True),
)

profile_patents = Table(
    "profile_patents",
    Base.metadata,
    Column("profile_id", Integer, ForeignKey("research_profiles.id", ondelete="CASCADE"), primary_key=True),
    Column("patent_id", Integer, ForeignKey("patents.id", ondelete="CASCADE"), primary_key=True),
)
