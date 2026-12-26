from fastapi import APIRouter
import requests
from app.config import settings
from app.services.football_api import get_all_leagues

router = APIRouter()




@router.get("/teams")
async def get_leagues():
    url = "https://api.sportmonks.com/v3/football/teams"

    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN
    }
    leagues = await get_all_leagues(url=url, params=params)

    return {"leagues": leagues}

