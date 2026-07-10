from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db, require_role
from app.models.user import User, UserRole
from app.schemas.research_profile import ResearchProfileCreate, ResearchProfileOut, ResearchProfileUpdate
from app.services import research_profile_service

router = APIRouter(prefix="/profiles", tags=["profiles"])


@router.get("/me", response_model=ResearchProfileOut)
def read_my_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = research_profile_service.get_by_user_id(db, current_user.id)
    if not profile:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research profile not found")
    return profile


@router.post("/me", response_model=ResearchProfileOut, status_code=status.HTTP_201_CREATED)
def create_my_profile(
    payload: ResearchProfileCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if research_profile_service.get_by_user_id(db, current_user.id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Research profile already exists")
    return research_profile_service.create_profile(db, current_user.id, payload)


@router.put("/me", response_model=ResearchProfileOut)
def update_my_profile(
    payload: ResearchProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = research_profile_service.get_by_user_id(db, current_user.id)
    if not profile:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research profile not found")
    return research_profile_service.update_profile(db, profile, payload)


@router.get("/{profile_id}", response_model=ResearchProfileOut)
def read_profile(
    profile_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.INNOVATION_MANAGER, UserRole.ADMINISTRATOR)),
):
    profile = research_profile_service.get_by_id(db, profile_id)
    if not profile:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research profile not found")
    return profile
