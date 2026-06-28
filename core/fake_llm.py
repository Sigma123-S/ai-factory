class FakeLLM:
    def generate(self, prompt: str) -> str:
        return '{"project": "demo", "files": [{"path": "main.py", "description": "print hello"}]}'