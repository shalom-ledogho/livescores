from sqlmodel import Session, select

from app.celery_app import celery_app
from app.database import engine
from app.models import Team
from app.services.football_api import get_all_teams


@celery_app.task(
    name="app.tasks.team_updates.sync_teams"
)
def sync_teams():

    teams = get_all_teams()

    inserted = 0
    updated = 0

    with Session(engine) as session:

        for item in teams:

            external_id = item["id"]

            statement = select(Team).where(
                Team.external_id == external_id
            )

            existing_team = session.exec(
                statement
            ).first()

            team_data = {
                "name": item["name"],
                "short_code": item.get("short_code"),
                "image_path": item.get("image_path")
            }

            if existing_team:

                for key, value in team_data.items():
                    setattr(existing_team, key, value)

                updated += 1

            else:

                new_team = Team(
                    external_id=external_id,
                    **team_data
                )

                session.add(new_team)

                inserted += 1

        session.commit()

    return {
        "total": len(teams),
        "inserted": inserted,
        "updated": updated
    }