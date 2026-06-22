from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import models, schemas, utils
from app.database import get_db
from app.oauth2 import create_access_token

router = APIRouter(tags=["Authentication"])


@router.post("/login", response_model=schemas.Token)
def login(
    # Removed user_credentials: schemas.UserCreate
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[Session, Depends(get_db)],
) -> schemas.Token:
    
    # OAuth2PasswordRequestForm automatically maps the 'username' field from the form.
    # Even if your database uses 'email', the form field will still be called 'username'.
    user = db.query(models.User).filter(models.User.email == form_data.username).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Credentials",
        )

    if not utils.verify(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid Credentials",
        )

    access_token = create_access_token(data={"user_id": user.id})
    return schemas.Token(access_token=access_token, token_type="bearer")