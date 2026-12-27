import httpx
import requests

from app.config import settings


# url = "https://api.sportmonks.com/v3/football"

date = "2026-12-20"

base_url = "https://api.sportmonks.com/v3/football"


async def get_all_leagues():
    url = "https://api.sportmonks.com/v3/football/leagues"
    
    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN
    }
    response = requests.get(url, params=params)

    response.raise_for_status()
    
    return response.json()

async def get_all_teams():
    url = "https://api.sportmonks.com/v3/football/teams"
    
    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN
    }
    response = requests.get(url, params=params)

    response.raise_for_status()
    
    return response.json()

async def get_all_players():
    url = "https://api.sportmonks.com/v3/football/players"
    
    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN
    }
    response = requests.get(url, params=params)

    response.raise_for_status()
    
    return response.json()


async def get_live_matches():
    url = f"https://api.sportmonks.com/v3/football/livescores/inplay"
    
    params = {
        "include": "participants;scores;events;state",
        "api_token": settings.SPORTMONKS_API_TOKEN
    }

    response = requests.get(url, params=params)
    
    response.raise_for_status()
    
    return response.json()
