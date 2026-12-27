import requests
from app.config import settings

date = "2026-12-20"

url = f"https://api.sportmonks.com/v3/football/fixtures/date/{date}"

params = {
    "api_token": settings.SPORTMONKS_API_TOKEN,
    "include": "participants;scores;league;state"
}

response = requests.get(url, params=params)

print("Status:", response.status_code)

result = response.json()

leagues = set()

import json

print("result:", json.dumps(result, indent = 2))

for fixture in result.get("data", []):
    print("\nMatch:", fixture.get("name"))
    print("Date:", fixture.get("starting_at"))
    print("League ID:", fixture.get("league_id"))
    print("State:", fixture.get("state"))
    print("Participants:", fixture.get("participants"))
    print("Scores:", fixture.get("scores"))

    league = fixture.get("league", {})

    if league:
        leagues.add(league.get("name"))

    print("League:", league.get("name"))
    print("League ID:", fixture.get("league_id"))

print("\nTotal leagues:", len(leagues))
print("Available leagues:", leagues)


# import requests
# from app.config import settings

# url = "https://api.sportmonks.com/v3/football/livescores/inplay"

# params = {
#     "api_token": settings.SPORTMONKS_API_TOKEN,
#     "include": "participants;scores"
# }

# response = requests.get(url, params=params)

# print(response.status_code)
# print(response.json())

