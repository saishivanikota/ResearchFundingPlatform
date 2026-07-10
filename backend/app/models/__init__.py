from app.models.associations import profile_patents, profile_publications
from app.models.patent import Patent
from app.models.publication import Publication
from app.models.research_profile import ResearchProfile
from app.models.user import User, UserRole

__all__ = [
    "User",
    "UserRole",
    "ResearchProfile",
    "Publication",
    "Patent",
    "profile_publications",
    "profile_patents",
]
