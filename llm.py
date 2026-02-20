import json
from urllib import request, error

class OllamaAPIError(Exception):
    pass

def generate_reply(ollama_url, model, prompt, temperature, max_tokens):
    url = f"{ollama_url.rstrip('/')}/api/generate"
    headers = {"Content-Type": "application/json"}
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": float(temperature),
            "num_predict": int(max_tokens)
        }
    }
    data = json.dumps(payload).encode("utf-8")
    req = request.Request(url, data=data, headers=headers, method="POST")
    try:
        with request.urlopen(req, timeout=30) as resp:
            resp_data = resp.read().decode("utf-8")
            result = json.loads(resp_data)
            reply = result.get("response", "").strip()
            if not reply:
                raise RuntimeError("Ollama response is empty.")
            return reply
    except error.URLError as e:
        raise OllamaAPIError(f"Could not reach Ollama at {ollama_url}: {e.reason}")
    except Exception as e:
        raise OllamaAPIError(f"Ollama API error: {e}")
