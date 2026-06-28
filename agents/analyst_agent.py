import json
from core.logger import get_logger

logger = get_logger("analyst")


class AnalystAgent:
    def __init__(self, llm):
        self.llm = llm

    def run(self, user_input: str):

        prompt = f"""
                        Ты — системный аналитик.

                        Сгенерируй СТРОГИЙ JSON ТЗ для Python проекта.

                        ВАЖНО:
                        - только JSON
                        - без текста
                        - без классов типа Calculator
                        - без выдуманных импортов
                        - только файлы проекта

                        ФОРМАТ:
                        {{
                        "project": "name",
                        "files": [
                            {{
                            "path": "main.py",
                            "description": "what file does"
                            }}
                        ]
                        }}

                        ПРАВИЛО:
                        - если калькулятор → только functions, НЕ классы
                        - НЕ создавай test_* файлы (их делает TesterAgent)

                        Запрос:
                        {user_input}
                        """

        response = self.llm.generate(prompt)

        try:
            data = json.loads(response)
        except Exception as e:
            logger.error(f"Bad JSON: {e}")
            data = {}

        if not isinstance(data, dict):
            data = {}

        if not data.get("project"):
            data["project"] = "demo_project"

        files = data.get("files")
        if not isinstance(files, list) or len(files) == 0:
            data["files"] = [
                {
                    "path": "main.py",
                    "description": "simple python script"
                }
            ]

        # ❗ ВАЖНО: удаляем любые test файлы из ТЗ
        data["files"] = [
            f for f in data["files"]
            if not f["path"].startswith("test")
        ]

        logger.info("Analyst OK")
        return data