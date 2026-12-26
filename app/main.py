from fastapi import FastAPI

from app.routers import matches, leagues


app = FastAPI()


app.include_router(matches.router)
app.include_router(leagues.router)


@app.get("/")
async def home():

    return {"message": "LiveScore API"}