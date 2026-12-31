# from app.services.football_api import get_all_fixtures

# response = get_all_fixtures()

# fixtures = response.get("data", [])

# print("Total fixtures returned:", len(fixtures))

# for fixture in fixtures:
#     print(
#         fixture["id"],
#         fixture["name"],
#         fixture["starting_at"]
#     )

# print("\nPagination information:")
# print(response.get("pagination"))

# from pprint import pprint

# from app.services.football_api import get_all_fixtures

# response = get_all_fixtures()

# fixtures = response.get("data", [])

# if fixtures:
#     pprint(fixtures[0])
# else:
#     print("No fixtures found.")

from app.services.football_api import get_all_leagues

response = get_all_leagues()

print("Total leagues:", len(response.get("data", [])))

if response.get("data"):
    print(response["data"][0])