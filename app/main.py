from fastapi import FastAPI

from app.routers import matches, leagues, teams, players


app = FastAPI(title = "Livescore API")


app.include_router(matches.router)
app.include_router(leagues.router)
app.include_router(teams.router)
app.include_router(players.router)


@app.get("/")
async def home():

    return {"message": "LiveScore API"}