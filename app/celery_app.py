# from celery import Celery

# from app.config import settings


# celery_app = Celery(
#     "livescore",
#     broker=settings.REDIS_URL,
#     backend=settings.REDIS_URL,
# )


# celery_app.conf.update(
#     timezone="Africa/Lagos",

#     enable_utc=True,

#     beat_schedule={

#         "update-live-matches": {

#             "task": "app.tasks.match_updates.update_live_matches",

#             "schedule": 30.0

#         }

#     }
# )

# celery_app.autodiscover_tasks(["app.tasks"])


# ______________________________
from celery import Celery

from app.config import settings


celery_app = Celery(
    "livescore",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    # include=["app.tasks.match_updates"]
    include=[
        "app.tasks.match_updates",
        "app.tasks.league_updates",
        "app.tasks.team_updates",
        "app.tasks.season_sync",
        "app.tasks.fixture_sync",
    ]
)


celery_app.conf.update(
    timezone="Africa/Lagos",

    enable_utc=True,

    beat_schedule={

        "update-live-matches": {

            "task": "app.tasks.match_updates.update_live_matches",

            "schedule": 30.0

        }

    }
)