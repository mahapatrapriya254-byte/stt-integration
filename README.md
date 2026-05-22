 STT Integration Layer

Task 9 - Speech to Text Integration using FastAPI

## How to Run
1. Install dependencies: pip install -r requirements.txt
2. Start server: uvicorn app.main:app --reload
3. Open docs: http://127.0.0.1:8000/docs

## Run Tests
pytest test_main.py -v

## Endpoints
- POST /transcripts - Submit a transcript
- GET / - Health check
