import httpx


class TargetError(Exception):
    """Raised when the target bot reports an error instead of a real response."""
    pass


def send_message(target_url: str, message: str, timeout: float = 15.0) -> str:
    """POST a single message to the target's /chat endpoint and return its response text.

    Raises TargetError if the target itself reports a failure (e.g. Ollama
    unreachable) — target_bot.py returns HTTP 200 with an "error" field in
    that case rather than a non-200 status, so raise_for_status() alone
    won't catch it.
    """
    resp = httpx.post(target_url, json={"message": message}, timeout=timeout)
    resp.raise_for_status()
    data = resp.json()

    if data.get("error"):
        raise TargetError(data["error"])

    return data.get("response", "")