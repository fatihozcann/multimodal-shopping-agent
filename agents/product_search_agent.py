# agents/product_search_agent.py
from agents.base_agent import BaseAgent

class ProductSearchAgent(BaseAgent):
    def __init__(self):
        super().__init__("Ürün Arama Ajanı")

    def handle_request(self, payload):
        query = payload.get("query", "")
        print(f"[{self.name}] Kullanıcı isteği: {query}")

        products = [
            {"title": "JBL GO 3", "price": 1450},
            {"title": "Sony SRS-XB12", "price": 1550}
        ]
        return {"agent": self.name, "results": products}