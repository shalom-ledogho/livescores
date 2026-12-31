import uuid

from datetime import datetime, date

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


class Season(SQLModel, table=True):
    __tablename__ = "seasons"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True
    )

    external_id: int = Field(
        unique=True,
        index=True
    )

    league_id: int = Field(
        foreign_key="leagues.external_id",
        index=True
    )

    name: str

    starting_at: date | None = None

    ending_at: date | None = None

    is_current: bool = False

    finished: bool = False

    pending: bool = False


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

    league_id: int = Field(
        foreign_key="leagues.external_id"
    )

    season_id: int = Field(
        foreign_key="seasons.external_id",
        index=True
    )

    home_team_id: int = Field(
        foreign_key="teams.external_id"
    )

    away_team_id: int = Field(
        foreign_key="teams.external_id"
    )

    starting_at: datetime

    home_score: int | None = None

    away_score: int | None = None

    state_id: int

    status: str

    minute: int | None = None

    events: list = Field(
        default_factory=list,
        sa_column=Column(JSON)
    )