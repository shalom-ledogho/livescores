from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from app.config import settings
# from redis.asyncio import Redis
import json
from redis import asyncio as aioredis

from app.services.football_api import get_live_matches


router = APIRouter(
    prefix="/matches",
    tags=["Matches"]
)

redis_client = aioredis.from_url(
    settings.REDIS_URL,
    decode_responses=True
)


@router.get("/live")
async def live_matches():
    # try:
    #     matches = await get_live_matches()

    #     return matches

    # except Exception as error:

    #     raise HTTPException(
    #         status_code=502,
    #         detail="Unable to retrieve live matches"
    #     )

    matches = await redis_client.get(
        "livescores:inplay"
    )

    if not matches:

        return []

    return json.loads(matches)

@router.websocket("/live/ws")
async def live_match_updates(websocket: WebSocket):

    await websocket.accept()

    pubsub = redis_client.pubsub()

    await pubsub.subscribe("livescores:updates")

    try:

        # Send the latest cached information first

        cached_matches = await redis_client.get(
            "livescores:inplay"
        )

        if cached_matches:

            await websocket.send_text(cached_matches)

        # Listen for new updates

        async for message in pubsub.listen():

            if message["type"] == "message":

                await websocket.send_text(
                    message["data"]
                )

    except WebSocketDisconnect:

        pass

    finally:

        await pubsub.unsubscribe("livescores:updates")

        await pubsub.aclose()


