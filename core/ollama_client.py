import requests


class OllamaClient:
    def __init__(self, model="llama3", host="http://localhost:11434"):
        self.model = model
        self.host = host

    def generate(self, prompt: str) -> str:
        url = f"{self.host}/api/generate"

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(url, json=payload)

        if response.status_code != 200:
            return f"ERROR: {response.text}"

        return response.json()["response"]