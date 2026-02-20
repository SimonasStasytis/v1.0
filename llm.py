import json
import urllib.request
import urllib.error

def _post_json(url: str, payload: dict, timeout: int = 120) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace") if e.fp else ""
        raise RuntimeError(f"HTTP {e.code} from Ollama. Body: {body[:500]}")
    except urllib.error.URLError as e:
        raise RuntimeError(f"Could not reach Ollama at {url}. Error: {e}")

def generate_email(
    ollama_url: str,
    model: str,
    prompt: str,
    temperature: float = 0.6,
    max_tokens: int = 700,
) -> str:
    """
    Uses Ollama generate endpoint (non-streaming) to produce the email text.
    """
    endpoint = ollama_url.rstrip("/") + "/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens,
        },
    }
    result = _post_json(endpoint, payload)
    text = (result.get("response") or "").strip()

    if not text:
        raise RuntimeError("Empty response from model. Check if the model is available in Ollama.")

    return text