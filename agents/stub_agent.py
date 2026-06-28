import sys

class StubAgent:

        def run(self, input_data):
            return f"[STUB] received: {input_data}"

    if __name__ == "__main__":
        input_data = sys.argv[1] if len(sys.argv) > 1 else ""
        agent = StubAgent()
        print(agent.run(input_data))