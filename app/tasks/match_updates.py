import json

import redis

from sqlmodel import Session, select

from app.celery_app import celery_app

from app.database import Database, engine

from app.models import Match

from app.config import settings

from app.services.football_api import get_live_matches


redis_client = redis.Redis.from_url(
    settings.REDIS_URL,
    decode_responses=True
)


def extract_match_data(fixture: dict):

    participants = fixture.get("participants", [])

    home_team = "Unknown"
    away_team = "Unknown"

    for team in participants:

        location = team.get("meta", {}).get("location")

        if location == "home":
            home_team = team.get("name")

        elif location == "away":
            away_team = team.get("name")

    home_score = 0
    away_score = 0

    for score in fixture.get("scores", []):

        score_data = score.get("score", {})

        if score_data.get("participant") == "home":
            home_score = score_data.get("goals", 0)

        elif score_data.get("participant") == "away":
            away_score = score_data.get("goals", 0)

    state = fixture.get("state") or {}

    status = state.get("name", "Unknown")

    events = fixture.get("events", [])

    return {

        "external_id": fixture["id"],

        "home_team": home_team,

        "away_team": away_team,

        "home_score": home_score,

        "away_score": away_score,

        "status": status,

        "minute": None,

        "events": events

    }


@celery_app.task(
    name="app.tasks.match_updates.update_live_matches"
)
def update_live_matches():

    response = get_live_matches()

    print("Response type:", type(response))
    print("Response:", response)

    fixtures = response.get("data", [])

    processed_matches = []

    with Session(engine) as session:

        for fixture in fixtures:

            data = extract_match_data(fixture)

            statement = select(Match).where(
                Match.external_id == data["external_id"]
            )

            existing_match = session.exec(
                statement
            ).first()

            if existing_match:

                for key, value in data.items():

                    if key != "external_id":

                        setattr(existing_match, key, value)

            else:

                new_match = Match(**data)

                session.add(new_match)

            processed_matches.append(data)

        session.commit()

    # Update Redis cache

    redis_client.set(
        "livescores:inplay",
        json.dumps(processed_matches),
        ex=60
    )

    # Broadcast updates to WebSocket subscribers

    redis_client.publish(
        "livescores:updates",
        json.dumps(processed_matches)
    )

    return {
        "updated": len(processed_matches)
    }