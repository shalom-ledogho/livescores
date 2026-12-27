from fastapi import APIRouter
import requests
from app.config import settings
from app.services.football_api import get_all_players

router = APIRouter()




@router.get("/players")
async def get_players():
    
    players = await get_all_players()

    return {"players": players}

