from datetime import datetime, timezone

from sqlmodel import Session, select

from app.celery_app import celery_app
from app.database import engine
from app.models import Match
from app.services.football_api import get_season_schedule

STATE_NAMES = {
    1: "Not Started",
    2: "1st Half",
    3: "Half Time",
    4: "Break",
    5: "Full Time",
    6: "Extra Time",
    7: "After Extra Time",
    8: "After Penalties",
    9: "Penalties",
    10: "Postponed",
    11: "Suspended",
    12: "Cancelled",
    13: "To Be Announced",
    14: "Walk Over",
    15: "Abandoned",
    16: "Delayed",
    17: "Awarded",
    18: "Interrupted",
    19: "Awaiting Updates",
    20: "Deleted",
    21: "Extra Time - Break",
    22: "2nd Half",
    23: "ET - 2nd Half",
    25: "Penalties - Break",
    26: "Pending",
}

def extract_fixture_data(fixture):

    # Identify home and away teams
    home_team_id = None
    away_team_id = None

    for participant in fixture.get("participants", []):

        location = participant.get("meta", {}).get("location")

        if location == "home":
            home_team_id = participant["id"]

        elif location == "away":
            away_team_id = participant["id"]

    # Extract current scores
    home_score = None
    away_score = None

    for score in fixture.get("scores", []):

        if score.get("description") == "CURRENT":

            participant = score.get("score", {}).get("participant")
            goals = score.get("score", {}).get("goals")

            if participant == "home":
                home_score = goals

            elif participant == "away":
                away_score = goals

    return {
        "external_id": fixture["id"],
        "league_id": fixture["league_id"],
        "season_id": fixture["season_id"],
        "home_team_id": home_team_id,
        "away_team_id": away_team_id,
        # "starting_at": datetime.fromisoformat(fixture["starting_at"]),
        "starting_at": datetime.fromisoformat(
                fixture["starting_at"]
            ).replace(tzinfo=timezone.utc),
        "home_score": home_score,
        "away_score": away_score,
        "state_id": fixture["state_id"],
        "status": STATE_NAMES.get(fixture["state_id"], "Unknown"),
    }

@celery_app.task(name="app.tasks.fixture_sync.sync_season_fixtures")
def sync_season_fixtures(season_id: int):
    response = get_season_schedule(season_id)

    fixtures = []

    for stage in response.get("data", []):
        for round_item in stage.get("rounds", []):
            fixtures.extend(round_item.get("fixtures", []))

    print(f"Found {len(fixtures)} fixtures for season {season_id}")

    inserted = 0
    updated = 0
    unchanged = 0
    skipped = 0

    with Session(engine) as session:

        # Load existing fixtures for this season once
        existing_matches = session.exec(
            select(Match).where(Match.season_id == season_id)
        ).all()

        existing_matches = {
            match.external_id: match
            for match in existing_matches
        }

        for fixture in fixtures:

            try:
                fixture_data = extract_fixture_data(fixture)

                if not fixture_data["home_team_id"] or not fixture_data["away_team_id"]:
                    skipped += 1
                    continue

                existing = existing_matches.get(
                    fixture_data["external_id"]
                )

                with session.begin_nested():

                    if existing is None:

                        match = Match(**fixture_data)

                        session.add(match)
                        session.flush()

                        existing_matches[match.external_id] = match
                        inserted += 1

                    else:

                        changed = False

                        for key, value in fixture_data.items():

                            if key in ("home_score", "away_score") and value is None:
                                continue

                            if getattr(existing, key) != value:
                                setattr(existing, key, value)
                                changed = True

                        if changed:
                            session.flush()
                            updated += 1
                        else:
                            unchanged += 1

            except Exception as exc:
                print(
                    f"Error processing fixture "
                    f"{fixture.get('id')}: {exc}"
                )
                skipped += 1

        session.commit()

    summary = {
        "season_id": season_id,
        "total": len(fixtures),
        "inserted": inserted,
        "updated": updated,
        "unchanged": unchanged,
        "skipped": skipped,
    }

    print(f"Fixture synchronization completed: {summary}")

    return summary
