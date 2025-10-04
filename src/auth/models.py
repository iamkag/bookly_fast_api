import sqlalchemy.dialects.postgresql as pg
from sqlmodel import SQLModel, Field, Column
from datetime import datetime
from uuid import UUID, uuid4

#Database model for User

class User(SQLModel, table=True):
    __tablename__ = "users"

    uid: UUID=Field(
        sa_column=Column(
            pg.UUID, # The actual column type in PostgreSQL (UUID type).
            nullable=False, # Column cannot be NULL → every row must have a value.
            primary_key=True, # This is the primary key of the table.
            default = uuid4 # If no value is provided, generate a new UUID by default.
        )
    )
    username: str
    email: str
    first_name: str
    last_name: str
    is_verified: bool= Field(default=False)
    password_hash: str=Field(exclude=True) # Exclude this field when serializing the model to JSON or other formats.
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP,default=datetime.now)) # This is the correct way to tell Pydantic-SQLAlchemy that this field corresponds to an actual database column.
    updated_at: datetime = Field(sa_column=Column(pg.TIMESTAMP,default=datetime.now))

    def __repr__(self) -> str:
        return f"User(username={self.username}, email={self.email})"