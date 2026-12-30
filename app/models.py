import uuid

from datetime import datetime

from sqlalchemy import Column, JSON
from sqlmodel import SQLModel, Field


class League(SQLModel, table=True):
    __tablename__ = "leagues"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True
    )

    external_id: int = Field(
        unique=True,
        index=True
    )

    name: str

    short_code: str | None = None

    image_path: str | None = None


class Team(SQLModel, table=True):
    __tablename__ = "teams"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True
    )

    external_id: int = Field(
        unique=True,
        index=True
    )

    name: str

    short_code: str | None = None

    image_path: str | None = None


class Match(SQLModel, table=True):
    __tablename__ = "matches"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True
    )

    external_id: int = Field(
        unique=True,
        index=True
    )

    season_id: int = Field(index=True)

    league_id: int = Field(
        foreign_key="leagues.external_id"
    )

    home_team_id: int = Field(
        foreign_key="teams.external_id"
    )

    away_team_id: int = Field(
        foreign_key="teams.external_id"
    )

    starting_at: datetime

    home_score: int = 0

    away_score: int = 0

    status: str

    minute: int | None = None

    events: list = Field(
        default_factory=list,
        sa_column=Column(JSON)
    )