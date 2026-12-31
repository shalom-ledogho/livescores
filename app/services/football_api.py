import requests

from app.config import settings

base_url = "https://api.sportmonks.com/v3/football"


def get_all_leagues():
    url = f"{base_url}/leagues"
    
    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN
    }
    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    response.raise_for_status()
    
    return response.json()

# def get_all_teams():
#     url = f"{base_url}/teams"
    
#     params = {
#         "api_token": settings.SPORTMONKS_API_TOKEN
#     }
#     response = requests.get(url, params=params)

#     response.raise_for_status()
    
#     return response.json()

def get_all_teams():

    url = f"{base_url}/teams"

    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN,
        "per_page": 25
    }

    all_teams = []
    page = 1

    while True:

        params["page"] = page

        response = requests.get(
            url,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        teams = result.get("data", [])

        all_teams.extend(teams)

        pagination = result.get("pagination", {})

        if not pagination.get("has_more", False):
            break

        page += 1

    return all_teams

def get_all_players():
    url = f"{base_url}/players"
    
    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN
    }
    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    response.raise_for_status()
    
    return response.json()


def get_live_matches():
    url = f"{base_url}/livescores/inplay"
    
    params = {
        "include": "participants;scores;events;state",
        "api_token": settings.SPORTMONKS_API_TOKEN
    }

    response = requests.get(
        url,
        params=params,
        timeout=30
    )
    
    response.raise_for_status()
    
    return response.json()

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


def get_fixtures_page(page=1):

    url = f"{base_url}/fixtures"

    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN,
        "per_page": 50,
        "page": page,
        "include": "participants;scores;events;state"
    }

    response = requests.get(
        url,
        params=params,
        timeout=(10, 90)
    )

    if response.status_code == 429:
        raise Exception(
            "Sportmonks rate limit reached. "
            "Stop synchronization and wait for the limit to reset."
        )

    response.raise_for_status()

    return response.json()

def get_season_schedule(season_id):

    url = f"{base_url}/schedules/seasons/{season_id}"

    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN,
    }

    response = requests.get(
        url,
        params=params,
        timeout=(10, 90)
    )

    if response.status_code == 429:
        raise Exception(
            "Sportmonks rate limit reached. "
            "Wait for the limit to reset."
        )

    response.raise_for_status()

    return response.json()

# def get_all_fixtures():

#     url = f"{base_url}/fixtures"

#     params = {
#         "api_token": settings.SPORTMONKS_API_TOKEN,
#         "per_page": 50,
#         "include": "participants;scores;events;state"
#     }

#     retry_strategy = Retry(
#         total=5,
#         connect=5,
#         read=5,
#         backoff_factor=2,
#         status_forcelist=[429, 500, 502, 503, 504],
#         allowed_methods=["GET"]
#     )

#     adapter = HTTPAdapter(max_retries=retry_strategy)

#     all_fixtures = []
#     page = 1

#     with requests.Session() as session:

#         session.mount("https://", adapter)

#         while True:

#             params["page"] = page

#             print(f"Requesting page {page}...")

#             response = session.get(
#                 url,
#                 params=params,
#                 timeout=(10, 90)
#             )

#             response.raise_for_status()

#             result = response.json()

#             fixtures = result.get("data", [])

#             all_fixtures.extend(fixtures)

#             pagination = result.get("pagination", {})

#             print(
#                 f"Page {page}: {len(fixtures)} fixtures retrieved. "
#                 f"Total: {len(all_fixtures)}"
#             )

#             if not pagination.get("has_more", False):
#                 break

#             page += 1

#     return all_fixtures


def get_all_seasons():

    url = f"{base_url}/seasons"

    params = {
        "api_token": settings.SPORTMONKS_API_TOKEN,
        "per_page": 50
    }

    all_seasons = []
    page = 1

    while True:

        params["page"] = page

        response = requests.get(
            url,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        seasons = result.get("data", [])

        all_seasons.extend(seasons)

        pagination = result.get("pagination", {})

        print(
            f"Page {page}: {len(seasons)} seasons retrieved. "
            f"Total: {len(all_seasons)}"
        )

        if not pagination.get("has_more", False):
            break

        page += 1

    return all_seasons
    
    
