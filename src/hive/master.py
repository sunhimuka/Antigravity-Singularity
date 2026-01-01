import logging
import os
from typing import Dict, List, Any
from core.agent import AgentCore
from .generator import SwarmGenerator

logger = logging.getLogger("HiveMaster")

class HiveMaster:
    """
    Coordinator for the Decentralized Agentic Ecosystem.
    Manages specialized agents and delegates sub-tasks.
    """
    def __init__(self, agent_core: AgentCore):
        self.core = agent_core
        self.swarm: Dict[str, Any] = {}
        
        # Initialize Swarm Generator
        agents_dir = os.path.join(os.path.dirname(__file__), "agents")
        self.generator = SwarmGenerator(agents_dir)
        
        logger.info("HiveMaster initialized with Swarm Generator.")

    def spawn_agent(self, role: str, agent_instance: Any):
        """
        Registers a specialized agent into the hive.
        """
        self.swarm[role] = agent_instance
        logger.info(f"Hive specialized agent spawned: {role}")

    def autonomously_generate_agent(self, name: str, logic: str):
        """
        OMNI-ZERO Capability: Generates, loads, and deploys a new agent type.
        """
        file_path = self.generator.generate_agent(name, logic)
        class_name = f"{name.capitalize()}Agent"
        agent_class = self.generator.load_agent_class(file_path, class_name)
        
        instance = agent_class(name)
        self.spawn_agent(name.capitalize(), instance)
        return instance

    def delegate(self, task_description: str):
        """
        Basic task delegation logic (placeholder for OMNI routing).
        """
        logger.info(f"HiveMaster delegating task: {task_description}")
        # In later OMNI phases, this will use an LLM router
        return f"Delegated: {task_description}"

    def get_swarm_status(self) -> str:
        roles = ", ".join(self.swarm.keys()) if self.swarm else "None"
        return f"Swarm Size: {len(self.swarm)} | Roles: {roles}"
