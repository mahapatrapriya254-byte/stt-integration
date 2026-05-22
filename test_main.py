from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_valid_transcript():
    response = client.post("/transcripts", json={"text": "Hello world", "language": "en"})
    assert response.status_code == 200

def test_empty_transcript():
    response = client.post("/transcripts", json={"text": "", "language": "en"})
    assert response.status_code == 400

def test_missing_language():
    response = client.post("/transcripts", json={"text": "Hello"})
    assert response.status_code == 422