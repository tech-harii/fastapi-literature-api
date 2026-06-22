from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime
from typing import Optional


# USER / AUTH SCHEMAS


class UserCreate(BaseModel):
    email: str
    password: str


class UserResponse(BaseModel):
    id: int
    email: EmailStr

    model_config = {"from_attributes": True}


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: int | None = None


# PAPER SCHEMAS


class PaperBase(BaseModel):
    title: str
    author: str
    year: int


class PaperCreate(PaperBase):
    pass


class PaperReponse(PaperBase):
    status: str
    id: int
    advisor_approved: bool
    owner_id: int

    model_config = {"from_attributes": True}


# NOTE SCHEMAS


class NoteBase(BaseModel):
    paper_id: int
    content: str


class NoteCreate(NoteBase):
    pass


class NoteResponse(NoteBase):
    id: int
    model_config = {"from_attributes": True}
