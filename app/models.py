from sqlalchemy import Column, JSON
from sqlmodel import SQLModel, Field
import uuid
from uuid import UUID


class Match(SQLModel, table=True):
    __tablename__ = 'matches'

    id: uuid.UUID = Field(default_factory = uuid.uuid4, primary_key=True)

    external_id: int = Field(
        unique=True,
        index=True
    )

    league_id: int

    home_team_id: int

    away_team_id: int

    home_score: int = 0

    away_score: int = 0

    status: str

    minute: int | None = None

    events: list = Field(
        default_factory=list,
        sa_column=Column(JSON)
    )
    