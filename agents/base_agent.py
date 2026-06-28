# agents/base_agent.py

class BaseAgent:
    def __init__(self, llm):
        self.llm = llm

    def run(self, input_data):
        raise NotImplementedError("Каждый агент должен реализовать метод run()")