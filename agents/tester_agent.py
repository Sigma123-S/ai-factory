import os
import subprocess
from core.logger import get_logger

logger = get_logger("tester")


class TesterAgent:

    def __init__(self, llm, memory):
        self.llm = llm
        self.memory = memory

    # ----------------------------
    # VALIDATION
    # ----------------------------
    def is_valid_python(self, code: str) -> bool:
        bad_words = [
            "Here", "These", "This", "Explanation", "Note",
            "tests import", "project's", "verifies"
        ]

        for w in bad_words:
            if w in code:
                return False

        return "def " in code or "import " in code

    # ----------------------------
    # CLEANER
    # ----------------------------
    def clean_code(self, text: str) -> str:
        text = text.replace("```python", "")
        text = text.replace("```", "")

        lines = text.split("\n")
        cleaned = []

        for line in lines:
            s = line.strip()

            if (
                s.startswith("Here") or
                s.startswith("These") or
                s.startswith("This") or
                s.startswith("Explanation") or
                s.startswith("Note") or
                s.startswith("The tests") or
                s.startswith("Test cases")
            ):
                continue

            cleaned.append(line)

        return "\n".join(cleaned).strip()

    # ----------------------------
    # MAIN RUN
    # ----------------------------
    def run(self, fix_mode=False, error=None):

        logger.info("Запуск тестировщика...")

        spec = self.memory.get("spec")
        if not spec:
            return {"returncode": 1, "output": "no spec"}

        project = spec.get("project", "demo_project")

        project_path = os.path.join("workspace", "projects", project)
        tests_path = os.path.join(project_path, "tests")

        os.makedirs(tests_path, exist_ok=True)

        # ----------------------------
        # PROMPT
        # ----------------------------
        prompt = f"""
                        Ты — Python тестировщик.

                        Сгенерируй ТОЛЬКО pytest код.

                        ПРАВИЛА:
                        - без текста
                        - без markdown
                        - без объяснений
                        - только Python

                        PROJECT:
                        {spec}
                        """

        if fix_mode:
            prompt += f"\nFix error:\n{error}\n"

        # ----------------------------
        # GENERATE
        # ----------------------------
        test_code = self.llm.generate(prompt)
        test_code = self.clean_code(test_code)

        # ----------------------------
        # VALIDATION (BEFORE SAVE)
        # ----------------------------
        if not self.is_valid_python(test_code):
            logger.error("LLM returned invalid test code")
            return {
                "returncode": 1,
                "output": "invalid test code"
            }

        # ----------------------------
        # SAVE
        # ----------------------------
        test_file = os.path.join(tests_path, "test_main.py")

        with open(test_file, "w", encoding="utf-8") as f:
            f.write(test_code)

        logger.info("Тесты созданы")

        # ----------------------------
        # RUN PYTEST
        # ----------------------------
        try:
            result = subprocess.run(
                ["python", "-m", "pytest", "tests", "-q", "-p", "no:cacheprovider"],
                cwd=project_path,
                env={**os.environ, "PYTHONPATH": project_path},
                capture_output=True,
                text=True
            )

            output = result.stdout + result.stderr

            logger.info(f"pytest returncode={result.returncode}")

            return {
                "returncode": result.returncode,
                "output": output
            }

        except Exception as e:
            logger.error(f"pytest crash: {e}")
            return {
                "returncode": 1,
                "output": str(e)
            }