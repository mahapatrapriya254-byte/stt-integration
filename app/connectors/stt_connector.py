import requests

WHISPER_URL = "http://localhost:9000/transcribe"

def send_to_whisper(audio_path: str):
    try:
        response = requests.post(WHISPER_URL, json={"audio": audio_path})
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        return {"error": "Whisper service is unavailable"}
    except requests.exceptions.Timeout:
        return {"error": "Whisper request timed out"}