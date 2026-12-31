from datetime import date

from sqlmodel import Session, select

from app.celery_app import celery_app
from app.database import engine
from app.models import League, Season
from app.services.football_api import get_all_seasons


@celery_app.task(
    name="app.tasks.season_sync.sync_seasons"
)
def sync_seasons():

    seasons = get_all_seasons()

    inserted = 0
    updated = 0
    skipped = 0

    with Session(engine) as session:

        # Get all existing league external IDs
        league_ids = set(
            session.exec(
                select(League.external_id)
            ).all()
        )

        for item in seasons:

            league_id = item.get("league_id")

            # Ensure the associated league exists
            if league_id not in league_ids:
                skipped += 1
                continue

            existing = session.exec(
                select(Season).where(
                    Season.external_id == item["id"]
                )
            ).first()

            season_data = {
                "name": item["name"],
                "league_id": league_id,
                "starting_at": (
                    date.fromisoformat(item["starting_at"])
                    if item.get("starting_at")
                    else None
                ),
                "ending_at": (
                    date.fromisoformat(item["ending_at"])
                    if item.get("ending_at")
                    else None
                ),
                "is_current": item.get("is_current", False),

                "finished": item.get("finished", False),

                "pending": item.get("pending", False),
            }

            if existing:

                for key, value in season_data.items():
                    setattr(existing, key, value)

                updated += 1

            else:

                new_season = Season(
                    external_id=item["id"],
                    **season_data
                )

                session.add(new_season)

                inserted += 1

        session.commit()

    return {
        "total": len(seasons),
        "inserted": inserted,
        "updated": updated,
        "skipped": skipped
    }