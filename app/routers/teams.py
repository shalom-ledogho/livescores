from fastapi import APIRouter
import requests
from app.config import settings
from app.services.football_api import get_all_teams

router = APIRouter()




@router.get("/teams")
async def get_teams():
    url = "https://api.sportmonks.com/v3/football/teams"

    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN
    }
    teams = await get_all_teams(url=url, params=params)

    return {"teams": teams}

