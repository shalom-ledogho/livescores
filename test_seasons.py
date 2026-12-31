from pprint import pprint

from app.services.football_api import get_all_seasons


seasons = get_all_seasons()

print(f"\nTotal seasons retrieved: {len(seasons)}")

if seasons:
    pprint(seasons[0])
else:
    print("No seasons returned.")