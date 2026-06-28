import subprocess
import os


class TestingMCP:

    def run_tests(self, path="workspace/projects"):

        if not os.path.exists(path):
            return {
                "returncode": 1,
                "output": "project not found"
            }

        result = subprocess.run(
            ["python", "-m", "pytest", path],
            capture_output=True,
            text=True
        )

        return {
            "returncode": result.returncode,
            "output": result.stdout + result.stderr
        }