from fastapi import FastAPI
from app.routers import transcripts

app = FastAPI(title="STT Integration Layer")

app.include_router(transcripts.router)

@app.get("/")
def root():
    return {"message": "STT Integration Layer is running"}