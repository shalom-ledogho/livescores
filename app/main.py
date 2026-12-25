from fastapi import FastAPI, Path

app = FastAPI()

@app.get('/')
async def token_gen():
    return "hello"