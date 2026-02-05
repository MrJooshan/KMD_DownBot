from fastapi import FastAPI, Request
from core.webhook import handle_webhook

app = FastAPI()


@app.get("/")
def root():
    return {"status": "KMD DownBot is running ✅"}


@app.post("/webhook")
async def webhook(request: Request):
    update = await request.json()
    handle_webhook(update)
    return {"ok": True}