import os
from core.logger import get_logger
from core.mcp_tools import MCPFileSystem

logger = get_logger("developer")


class DeveloperAgent:

    def __init__(self, llm, memory):
        self.llm = llm
        self.memory = memory
        self.fs = MCPFileSystem()

    def clean(self, code: str):
        return code.replace("```python", "").replace("```", "").strip()

    def run(self, fix_mode=False, error=None):

        spec = self.memory.get("spec")
        if not spec:
            logger.error("No spec")
            return

        project = spec.get("project", "demo_project")
        files = spec.get("files", [])

        project_path = f"workspace/projects/{project}"
        os.makedirs(project_path, exist_ok=True)

        # ✅ ДЕЛАЕМ ПАКЕТ PYTHON
        init_file = os.path.join(project_path, "__init__.py")
        with open(init_file, "w", encoding="utf-8") as f:
            f.write("")

        for file in files:

            # ❌ тесты НЕ генерируем тут
            if file["path"].startswith("test"):
                continue

            file_path = os.path.join(project_path, file["path"])
            os.makedirs(os.path.dirname(file_path), exist_ok=True)

            prompt = f"""
                            Ты Python разработчик.

                            ВАЖНО:
                            - верни ТОЛЬКО код
                            - без markdown
                            - без объяснений
                            - без классов если не нужно

                            ФАЙЛ:
                            {file["path"]}

                            ОПИСАНИЕ:
                            {file["description"]}
                            """

            if fix_mode:
                prompt += f"\nИсправь ошибку:\n{error}"

            code = self.llm.generate(prompt)
            code = self.clean(code)

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(code)

            logger.info(f"Created: {file['path']}")