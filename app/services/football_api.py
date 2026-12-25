import httpx

from app.config import settings


# BASE_URL = "https://api.sportmonks.com/v3/football"

date = "2026-12-20"

BASE_URL = f"https://api.sportmonks.com/v3/football/fixtures/date/{date}"


async def get_live_matches():

    url = f"{BASE_URL}/livescores/inplay"

    params = {
        "include": "participants;scores;events;state"
    }

    headers = {
        "Authorization": settings.SPORTMONKS_API_TOKEN
    }

    async with httpx.AsyncClient() as client:

        response = await client.get(
            url,
            params=params,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        return response.json()