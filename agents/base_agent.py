# agents/base_agent.py
from typing import Dict, Any

class BaseAgent:
    def __init__(self, name: str):
        self.name = name

    def handle_request(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Alt sınıflar bu metodu override eder."""
        raise NotImplementedError