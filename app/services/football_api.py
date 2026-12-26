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


async def get_live_matches():

    # url = f"{url}/livescores/inplay"

    endpoint = f"{base_url}/fixtures/date/{date}"

    params = {
        "include": "participants;scores;events;state"
    }

    headers = {
        "Authorization": settings.SPORTMONKS_API_TOKEN
    }

    async with httpx.AsyncClient() as client:

        response = await client.get(
            url = endpoint,
            params=params,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        return response.json()