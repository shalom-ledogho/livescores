from fastapi import FastAPI

from app.routers import matches, leagues, teams


app = FastAPI()


app.include_router(matches.router)
app.include_router(leagues.router)
app.include_router(teams.router)


@app.get("/")
async def home():

    return {"message": "LiveScore API"}