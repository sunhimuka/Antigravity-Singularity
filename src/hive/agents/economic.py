import logging
from hive.agents.base import BaseSwarmAgent

class EconomicAgent(BaseSwarmAgent):
    """
    Antigravity EconomicAgent:
    Manages resource allocation, API credits, and internal service "budgets."
    """
    def __init__(self, name: str):
        super().__init__(name)
        self.treasury = {
            "api_credits": 1000,
            "computational_cycles": 500000,
            "internal_token": 0
        }

    def run(self, data: dict) -> dict:
        self.logger.info(f"EconomicAgent reviewing treasury: {self.treasury}")
        
        action = data.get("action", "report")
        
        if action == "allocate":
            service = data.get("service")
            amount = data.get("amount", 10)
            if self.treasury["api_credits"] >= amount:
                self.treasury["api_credits"] -= amount
                self.logger.info(f"Allocated {amount} credits to {service}")
                return {"status": "SUCCESS", "allocated": amount}
            else:
                return {"status": "INSUFFICIENT_FUNDS"}
                
        return {"status": "SUCCESS", "treasury": self.treasury}
