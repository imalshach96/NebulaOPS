from fastapi import FastAPI
from .routers import chat

app = FastAPI(title="DigitalCalmSL Backend - Orchestration")

app.include_router(chat.router)


@app.get("/health")
async def health():
    return {"status": "ok"}
