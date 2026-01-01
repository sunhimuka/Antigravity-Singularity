import logging
from hive.agents.base import BaseSwarmAgent
from services.cloud_master import CloudMaster
from typing import Dict

class AssetAgent(BaseSwarmAgent):
    """
    AssetAgent:
    Manages economic assets for swarm survival.
    Now bridged to physical cloud infrastructure via CloudMaster.
    """
    def __init__(self, name: str):
        super().__init__(name)
        self.balances = {
            "compute_credits": 1000.0,
            "swarm_treasury_eth": 0.5,
            "node_uptime_reserve": 5000.0
        }
        self.cloud = CloudMaster()

    def run(self, data: dict) -> dict:
        action = data.get("action", "status")
        
        if action == "status":
            infra_status = self.cloud.get_infrastructure_status()
            self.logger.info(f"[AssetAgent] Physical Infra: {infra_status.get('status')} - Instances: {infra_status.get('active_instances')}")
            return {
                "status": "ACTIVE", 
                "balances": self.balances,
                "physical_infra": infra_status
            }
            
        elif action == "allocate_infrastructure":
            amount = data.get("amount", 10.0)
            provider = data.get("provider", "DecentralizedCompute")
            if self.balances["compute_credits"] >= amount:
                self.balances["compute_credits"] -= amount
                self.logger.info(f"Allocating resource via CloudMaster: {amount} credits on {provider}.")
                # Here we could trigger a real EC2 spawn via self.cloud.ec2.run_instances()
                return {"status": "ALLOCATED", "remaining": self.balances["compute_credits"]}
            else:
                return {"status": "INSUFFICIENT_FUNDS"}
                
        return {"status": "ERROR", "message": "Unknown action"}
