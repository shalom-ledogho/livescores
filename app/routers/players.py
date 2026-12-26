from fastapi import APIRouter
import requests
from app.config import settings
from app.services.football_api import get_all_players

router = APIRouter()




@router.get("/players")
async def get_players():
    url = "https://api.sportmonks.com/v3/football/players"

    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN
    }
    players = await get_all_players(url=url, params=params)

    return {"players": players}

