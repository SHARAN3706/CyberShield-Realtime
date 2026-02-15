from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

logs = []

class URLData(BaseModel):
    url: str
    timestamp: str

@app.post("/analyze")
def analyze(data: URLData):
    threat_level = "SAFE"

    if "login" in data.url or "verify" in data.url:
        threat_level = "MEDIUM"

    if "free-money" in data.url or "crypto-giveaway" in data.url:
        threat_level = "HIGH"

    logs.append({
        "url": data.url,
        "timestamp": data.timestamp,
        "threat": threat_level
    })

    return {"status": "received"}

@app.get("/logs")
def get_logs():
    return logs
