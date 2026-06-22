from datetime import datetime
from sqlalchemy import ForeignKey, text, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import TIMESTAMP
from app.database import Base


class User(Base):

    __tablename__ = "users"

    id : Mapped[int] = mapped_column(primary_key=True)
    email : Mapped[str] = mapped_column(nullable=False, unique=True)
    password : Mapped[str] = mapped_column(nullable=False)

    papers: Mapped[list["Paper"]] = relationship(back_populates="owner")


class Paper(Base):

    __tablename__ = "papers"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title : Mapped[str] = mapped_column(nullable=False)
    author : Mapped[str] = mapped_column(nullable=False)
    year : Mapped[int] = mapped_column(nullable=False)
    status: Mapped[str] = mapped_column(nullable=True, server_default=text("'to read'"))
    advisor_approved: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("false"))

    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    # Added: One-to-Many relationship (A paper can have many notes)
    # cascade="all, delete-orphan" ensures notes are deleted if the paper is deleted in the app layer
    notes: Mapped[list["Note"]] = relationship(back_populates="paper", cascade="all, delete-orphan")
    owner: Mapped["User"] = relationship(back_populates="papers")

class Note(Base):

    __tablename__ = "notes"

    id : Mapped[int] = mapped_column(primary_key=True)
    content : Mapped[str] = mapped_column(nullable=False)
    paper_id : Mapped[int] = mapped_column(ForeignKey("papers.id", ondelete="CASCADE"))

    # Added: Many-to-One relationship (Each note belongs to a specific paper)
    paper: Mapped["Paper"] = relationship(back_populates="notes")

    