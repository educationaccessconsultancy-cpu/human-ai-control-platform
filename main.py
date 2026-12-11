
from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="HUMAN-AI CONTROL",
    description=(
        "AI Oversight, Communication Monitoring "
        "and Human Supervisory Control Platform "
        "developed by AAMUSH TECHNOLOGIES."
    ),
    version="0.1.0"
)


@app.get("/")
async def home():
    return {
        "application": "HUMAN-AI CONTROL",
        "organisation": "AAMUSH TECHNOLOGIES",
        "developer": "Dr. James K. Mushi, PhD",
        "version": "0.1.0",
        "status": "operational",
        "message": "AI oversight platform initialized."
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
