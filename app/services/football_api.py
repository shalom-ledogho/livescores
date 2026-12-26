import httpx
import requests

from app.config import settings


# url = "https://api.sportmonks.com/v3/football"

date = "2026-12-20"

base_url = "https://api.sportmonks.com/v3/football"


async def get_all_leagues(url, params):
    response = requests.get(url, params=params)

    response.raise_for_status()
    
    return response.json()

async def get_all_teams(url, params):
    response = requests.get(url, params=params)

    response.raise_for_status()
    
    return response.json()

async def get_all_players(url, params):
    response = requests.get(url, params=params)

    response.raise_for_status()
    
    return response.json()


async def get_live_matches(url, params):

    response = requests.get(url, params=params)
    
    response.raise_for_status()
    
    return response.json()
