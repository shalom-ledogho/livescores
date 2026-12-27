from fastapi import APIRouter, HTTPException
from app.config import settings

from app.services.football_api import get_live_matches


router = APIRouter(
    prefix="/matches",
    tags=["Matches"]
)


@router.get("/live")
async def live_matches():
    try:
        matches = await get_live_matches()

        return matches

    except Exception as error:

        raise HTTPException(
            status_code=502,
            detail="Unable to retrieve live matches"
        )