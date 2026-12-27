from fastapi import APIRouter
import requests
from app.config import settings
from app.services.football_api import get_all_leagues

router = APIRouter()




@router.get("/leagues")
async def get_leagues():
    
    leagues = await get_all_leagues()

    return {"leagues": leagues}

