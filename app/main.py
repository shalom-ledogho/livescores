from fastapi import FastAPI

from app.routers import matches


app = FastAPI()


app.include_router(matches.router)


@app.get("/")
async def home():

    return {"message": "LiveScore API"}