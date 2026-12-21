def handle_text(text: str) -> dict:
    """Determine the intent of a voice command."""
    if not isinstance(text, str) or not text.strip():
        return {"intent": "error", "message": "Пустая команда"}
    command = text.strip().lower()
    if command == "стоп":
        return {"intent": "stop"}
    if command.startswith("открой "):
        return {"intent": "open", "target": command[7:].strip()}
    return {"intent": "question", "query": command}
