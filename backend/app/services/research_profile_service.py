from sqlalchemy.orm import Session

from app.models.research_profile import ResearchProfile
from app.schemas.research_profile import ResearchProfileCreate, ResearchProfileUpdate


def get_by_user_id(db: Session, user_id: int) -> ResearchProfile | None:
    return db.query(ResearchProfile).filter(ResearchProfile.user_id == user_id).first()


def get_by_id(db: Session, profile_id: int) -> ResearchProfile | None:
    return db.query(ResearchProfile).filter(ResearchProfile.id == profile_id).first()


def create_profile(db: Session, user_id: int, payload: ResearchProfileCreate) -> ResearchProfile:
    profile = ResearchProfile(user_id=user_id, **payload.model_dump())
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


def update_profile(db: Session, profile: ResearchProfile, payload: ResearchProfileUpdate) -> ResearchProfile:
    for field, value in payload.model_dump().items():
        setattr(profile, field, value)
    db.commit()
    db.refresh(profile)
    return profile
