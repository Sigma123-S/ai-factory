from core.orchestrator import Orchestrator
from core.fake_llm import FakeLLM
from core.ollama_client import OllamaClient


def main():

    print("=== AI FACTORY ===")
    print("1 - FakeLLM")
    print("2 - Ollama")

    choice = input("Выбор: ")

    if choice == "1":
        llm = FakeLLM()
    else:
        llm = OllamaClient()

    orchestrator = Orchestrator(llm)

    while True:

        user_input = input("\nВведите задачу (exit для выхода): ")

        if user_input.lower() == "exit":
            break

        result = orchestrator.run(user_input)

        print("\n=== RESULT ===")
        print(result)


if __name__ == "__main__":
    main()