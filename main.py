# main.py
from agents.orchestrator_agent import OrchestratorAgent

if __name__ == "__main__":
    orchestrator = OrchestratorAgent()

    user_query = "1500 TL civarında bluetooth hoparlör arıyorum."
    response = orchestrator.route(user_query)
    print("\n🚀 Ajan yanıtı:")
    print(response)