from fastapi import APIRouter
import requests
from app.config import settings
from app.services.football_api import get_all_teams

router = APIRouter()




@router.get("/teams")
async def get_teams():
    
    teams = await get_all_teams()

    return {"teams": teams}

