from fastapi import Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas
from app.database import get_db
from app.oauth2 import get_current_user

router = APIRouter(prefix="/papers", tags=["Papers"])


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=schemas.PaperReponse
)
def create_paper(
    post: schemas.PaperCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    new_paper = models.Paper(owner_id=current_user.id, **post.model_dump())

    db.add(new_paper)
    db.commit()
    db.refresh(new_paper)

    return new_paper


@router.get("/", response_model=List[schemas.PaperReponse])
def get_all_papers(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    limit: int = 10,
    skip: int = 0,
):

    papers = (
        db.query(models.Paper)
        .filter(models.Paper.owner_id == current_user.id)
        .limit(limit)
        .offset(skip)
        .all()
    )

    return papers


@router.get("/{id}", response_model=schemas.PaperReponse)
def get_by_id(
    id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    paper = (
        db.query(models.Paper)
        .filter(models.Paper.id == id, models.Paper.owner_id == current_user.id)
        .first()
    )

    if not paper:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"No papers with id:{id}!"
        )

    return paper


@router.put(
    "/{id}", status_code=status.HTTP_202_ACCEPTED, response_model=schemas.PaperReponse
)
def change_by_id(
    id: int,
    Paper: schemas.PaperCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    paper_query = db.query(models.Paper).filter(
        models.Paper.id == id, models.Paper.owner_id == current_user.id
    )
    paper = paper_query.first()

    if not paper:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"No papers with id: {id}!"
        )

    paper_query.update(**Paper.model_dump(), synchronize_session=False)

    db.commit()
    db.refresh(paper)

    return paper


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_by_id(
    id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    paper = (
        db.query(models.Paper)
        .filter(models.Paper.id == id, models.Paper.owner_id == current_user.id)
        .first()
    )

    if not paper:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Paper with ID:{id} not found!",
        )

    db.delete(paper)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)
