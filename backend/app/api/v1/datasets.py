from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.patent import Patent
from app.models.publication import Publication
from app.models.user import User
from app.schemas.patent import PatentOut
from app.schemas.publication import PublicationOut
from app.services import dataset_service, research_profile_service
from app.services.external import openalex_client, patentsview_client

router = APIRouter(tags=["datasets"])


def _get_profile_or_404(db: Session, user: User):
    profile = research_profile_service.get_by_user_id(db, user.id)
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Create a research profile before ingesting publications or patents",
        )
    return profile


@router.post("/publications/ingest", response_model=list[PublicationOut])
def ingest_publications(
    query: str = Query(..., min_length=2),
    limit: int = Query(10, ge=1, le=25),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile_or_404(db, current_user)
    records = openalex_client.search_publications(query, limit)
    return dataset_service.upsert_publications(db, profile, records)


@router.get("/publications", response_model=list[PublicationOut])
def list_publications(
    mine: bool = Query(False, description="Only publications linked to my profile"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if mine:
        profile = _get_profile_or_404(db, current_user)
        return profile.publications
    return db.query(Publication).order_by(Publication.created_at.desc()).limit(100).all()


@router.post("/patents/ingest", response_model=list[PatentOut])
def ingest_patents(
    query: str = Query(..., min_length=2),
    limit: int = Query(10, ge=1, le=25),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile_or_404(db, current_user)
    records = patentsview_client.search_patents(query, limit)
    return dataset_service.upsert_patents(db, profile, records)


@router.get("/patents", response_model=list[PatentOut])
def list_patents(
    mine: bool = Query(False, description="Only patents linked to my profile"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if mine:
        profile = _get_profile_or_404(db, current_user)
        return profile.patents
    return db.query(Patent).order_by(Patent.created_at.desc()).limit(100).all()
