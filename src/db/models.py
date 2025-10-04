# SQL Models
import sqlalchemy.dialects.postgresql as pg
from sqlmodel import SQLModel, Field, Column
from datetime import datetime, date
from uuid import UUID, uuid4

class Book(SQLModel, table=True): # So: Book is both a Python class and a table in the DB.
    __tablename__ = "books"
    uid: UUID=Field(
        sa_column=Column(
            pg.UUID, # The actual column type in PostgreSQL (UUID type).
            nullable=False, # Column cannot be NULL → every row must have a value.
            primary_key=True, # This is the primary key of the table.
            default = uuid4 # If no value is provided, generate a new UUID by default.
        )
    )
    title: str
    author: str
    publisher: str
    published_date: date
    page_count: int
    language: str
    #created_at: datetime = Field(Column(pg.TIMESTAMP,default=datetime.now)) # This is a pydantic column.
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP,default=datetime.now)) # This is the correct way to tell Pydantic-SQLAlchemy that this field corresponds to an actual database column.
    updated_at: datetime = Field(sa_column=Column(pg.TIMESTAMP,default=datetime.now))

    def __repr__(self) -> str:
        return f"Book(title={self.title}, author={self.author})"