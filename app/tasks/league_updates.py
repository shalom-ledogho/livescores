from sqlmodel import Session, select

from app.celery_app import celery_app
from app.database import engine
from app.models import League
from app.services.football_api import get_all_leagues


@celery_app.task(
    name="app.tasks.league_updates.sync_leagues"
)
def sync_leagues():

    response = get_all_leagues()

    leagues = response.get("data", [])

    inserted = 0
    updated = 0

    with Session(engine) as session:

        for item in leagues:

            external_id = item["id"]

            statement = select(League).where(
                League.external_id == external_id
            )

            existing_league = session.exec(
                statement
            ).first()

            league_data = {
                "name": item["name"],
                "short_code": item.get("short_code"),
                "image_path": item.get("image_path")
            }

            if existing_league:

                for key, value in league_data.items():
                    setattr(existing_league, key, value)

                updated += 1

            else:

                new_league = League(
                    external_id=external_id,
                    **league_data
                )

                session.add(new_league)

                inserted += 1

        session.commit()

    return {
        "total": len(leagues),
        "inserted": inserted,
        "updated": updated
    }