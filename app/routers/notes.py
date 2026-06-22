from fastapi import Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas
from app.database import get_db
from app.oauth2 import get_current_user

router = APIRouter(prefix="/notes", tags=["Notes"])


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=schemas.NoteResponse
)
def create_note(
    note: schemas.NoteCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    paper = (
        db.query(models.Paper)
        .filter(
            models.Paper.id == note.paper_id, models.Paper.owner_id == current_user.id
        )
        .first()
    )
    if not paper:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Paper with id:{note.paper_id} not found!",
        )

    new_note = models.Note(**note.model_dump())

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note


@router.get(
    "/", status_code=status.HTTP_200_OK, response_model=List[schemas.NoteResponse]
)
def get_all_notes(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    limit: int = 10,
):

    db_query = (
        db.query(models.Note)
        .join(models.Paper, models.Note.paper_id == models.Paper.id)
        .filter(models.Paper.owner_id == current_user.id)
        .limit(limit)
        .all()
    )

    return db_query


@router.get(
    "/{id}", status_code=status.HTTP_200_OK, response_model=schemas.NoteResponse
)
def get_note_by_id(
    id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    db_query = (
        db.query(models.Note)
        .join(models.Paper, models.Note.paper_id == models.Paper.id)
        .filter(models.Note.id == id, models.Paper.owner_id == current_user.id)
        .first()
    )

    if not db_query:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Note with ID:{id} not found!",
        )

    return db_query


@router.put(
    "/{id}", status_code=status.HTTP_200_OK, response_model=schemas.NoteResponse
)
def change_note(
    id: int,
    note: schemas.NoteCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    db_query = (
        db.query(models.Note)
        .join(models.Paper, models.Note.paper_id == models.Paper.id)
        .filter(models.Note.id == id, models.Paper.owner_id == current_user.id)
    )
    existing_note = db_query.first()

    if not existing_note:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Note with ID:{id} not found!",
        )

    db_query.update(note.model_dump(), synchronize_session=False)
    db.commit()
    db.refresh(existing_note)

    return existing_note


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note_id(
    id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    db_query = (
        db.query(models.Note)
        .join(models.Paper, models.Note.paper_id == models.Paper.id)
        .filter(models.Note.id == id, models.Paper.owner_id == current_user.id)
    )
    gone = db_query.first()

    if not gone:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Note with ID:{id} not found!",
        )

    db.delete(gone)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)
