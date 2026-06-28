import json
from core.logger import get_logger

logger = get_logger("parser")


class AnalystParser:

    REQUIRED_KEYS = ["project", "files"]

    def parse(self, text: str):
        try:
            text = text.replace("```json", "").replace("```", "").strip()
            data = json.loads(text)

            if not isinstance(data, dict):
                raise ValueError("Not a dict")

            for key in self.REQUIRED_KEYS:
                if key not in data:
                    raise ValueError(f"Missing key: {key}")

            if not isinstance(data["files"], list):
                raise ValueError("files must be list")

            return data

        except Exception as e:
            logger.error(f"Invalid LLM output: {e}")

            return {
                "project": "fallback_project",
                "files": [
                    {
                        "path": "main.py",
                        "description": "print hello world"
                    }
                ]
            }