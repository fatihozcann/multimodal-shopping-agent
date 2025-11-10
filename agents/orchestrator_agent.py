# agents/orchestrator_agent.py
from agents.product_search_agent import ProductSearchAgent

class OrchestratorAgent:
    def __init__(self):
        self.product_agent = ProductSearchAgent()

    def route(self, user_input: str):
        """Kullanıcı girdisine göre uygun ajana yönlendirir."""
        if "hoparlör" in user_input.lower():
            response = self.product_agent.handle_request({"query": user_input})
        else:
            response = {"message": "Şu anda sadece ürün arama desteği aktif."}
        return response