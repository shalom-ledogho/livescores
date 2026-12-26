from fastapi import APIRouter, HTTPException
from app.config import settings

from app.services.football_api import get_live_matches


router = APIRouter(
    prefix="/matches",
    tags=["Matches"]
)


@router.get("/live")
async def live_matches():
    endpoint = f"https://api.sportmonks.com/v3/football/livescores/inplay"

    params = {
            "include": "participants;scores;events;state",
            "api_token": settings.SPORTMONKS_API_TOKEN
        }
    try:

        matches = await get_live_matches(url = endpoint, params = params)

        return matches

    except Exception as error:

        raise HTTPException(
            status_code=502,
            detail="Unable to retrieve live matches"
        )