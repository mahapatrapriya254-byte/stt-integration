def validate_transcript(data: dict):
    errors = []

    if not data.get("text"):
        errors.append("Transcript text is missing or empty")

    if not data.get("language"):
        errors.append("Language field is required")

    if data.get("text") and len(data["text"].strip()) < 3:
        errors.append("Transcript text is too short")

    return errors