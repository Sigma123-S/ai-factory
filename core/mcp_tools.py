import os
import subprocess
from core.logger import get_logger

class MCPFileSystem:

    def create_directory(self, project):
        path = os.path.join("workspace/projects", project)
        os.makedirs(path, exist_ok=True)

        self.ensure_init(path)

        return path

    def ensure_init(self, project_path):
        for root, dirs, files in os.walk(project_path):
            init_file = os.path.join(root, "__init__.py")
            if not os.path.exists(init_file):
                with open(init_file, "w", encoding="utf-8") as f:
                    f.write("")
                    
    def write_file(self, project, file_path, content):

        full_path = os.path.join("workspace/projects", project, file_path)

        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)


class MCPTesting:

    def run_pytest(self, project_path: str):

        # корень проекта (workspace/projects/<project>)
        project_path = os.path.abspath(project_path)

        env = os.environ.copy()

        # ВАЖНО: добавляем workspace/projects в PYTHONPATH
        base_path = os.path.abspath("workspace/projects")
        env["PYTHONPATH"] = base_path

        logger.info(f"Запуск pytest: {project_path}")

        result = subprocess.run(
            ["python", "-m", "pytest", "-q"],
            cwd=project_path,
            env=env,
            capture_output=True,
            text=True
        )

        output = result.stdout + result.stderr

        passed = output.count("PASSED")
        failed = output.count("FAILED")

        return {
            "returncode": result.returncode,
            "output": output,
            "passed": passed,
            "failed": failed
        }