import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3"  # change if needed


def call_ollama(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": 250,
                "temperature": 0.6
            }
        },
        timeout=120
    )
    return response.json()["response"]
