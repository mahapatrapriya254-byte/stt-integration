from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.validators.transcript_validator import validate_transcript

router = APIRouter()

class TranscriptRequest(BaseModel):
    text: str
    language: str

@router.post("/transcripts")
def ingest_transcript(payload: TranscriptRequest):
    data = payload.dict()

    errors = validate_transcript(data)
    if errors:
        raise HTTPException(status_code=400, detail=errors)

    return {
        "status": "success",
        "message": "Transcript received",
        "data": data
    }