from core.memory import Memory
from core.logger import get_logger
from agents.analyst_agent import AnalystAgent
from agents.developer_agent import DeveloperAgent
from agents.tester_agent import TesterAgent

logger = get_logger("orchestrator")


from core.memory import Memory
from core.logger import get_logger
from agents.analyst_agent import AnalystAgent
from agents.developer_agent import DeveloperAgent
from agents.tester_agent import TesterAgent

logger = get_logger("orchestrator")


class Orchestrator:

    def __init__(self, llm):
        self.llm = llm
        self.memory = Memory()

        self.analyst = AnalystAgent(llm)
        self.developer = DeveloperAgent(llm, self.memory)
        self.tester = TesterAgent(llm, self.memory)

    def run(self, user_input: str):

        logger.info("START PIPELINE")

        # ----------------------
        # 1. ANALYST
        # ----------------------
        spec = self.analyst.run(user_input)

        if not isinstance(spec, dict):
            logger.error("Analyst вернул не JSON")
            return self.memory.dump()

        self.memory.set("spec", spec)
        logger.info("Analyst done")

        # ----------------------
        # 2. DEVELOPER (первый запуск)
        # ----------------------
        self.developer.run()
        logger.info("Developer done")

        # ----------------------
        # 3. TEST LOOP
        # ----------------------
        for i in range(3):

            logger.info(f"TEST RUN {i+1}")

            result = self.tester.run()
            self.memory.set("test_result", result)

            # успех
            if result["returncode"] == 0:
                logger.info("TESTS PASSED")
                break

            # ошибка → фикс кода
            logger.error("TEST FAILED → FIX CODE")

            self.developer.run(
                fix_mode=True,
                error=result["output"]
            )

        return self.memory.dump()