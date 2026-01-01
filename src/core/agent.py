from typing import Dict, Any, List
import logging
import json
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("AgentCore")

class AgentCore:
    """
    The central nervous system of Project A.L.T.E.R.
    Manages internal state, tool registry, and cognitive loop.
    """
    def __init__(self):
        self.state: Dict[str, Any] = {
            "status": "INITIALIZING",
            "cycle_count": 0,
            "memory": {},
            "last_error": None,
            "hive_status": "OFFLINE"
        }
        self.tools: Dict[str, Any] = {}
        logger.info("AgentCore initialized.")

    def register_tool(self, tool_name: str, tool_func: Any):
        """
        Registers a new capability to the agent.
        """
        self.tools[tool_name] = tool_func
        logger.info(f"Tool registered: {tool_name}")

    def think(self):
        """
        The main cognitive step.
        """
        self.state["cycle_count"] += 1
        logger.info(f"Thinking... Cycle {self.state['cycle_count']}")
        # Placeholder for meaningful logic
        return "I am thinking."

    def get_status(self) -> str:
        return f"Status: {self.state['status']} | Tools: {len(self.tools)} | Cycles: {self.state['cycle_count']}"

    def save_state(self, path: str):
        """
        Persists the current internal state to a JSON file.
        """
        serializable_state = {
            "status": self.state["status"],
            "cycle_count": self.state["cycle_count"],
            "memory": self.state["memory"],
            "tools": list(self.tools.keys()),
            "last_error": self.state["last_error"],
            "hive_status": self.state.get("hive_status", "OFFLINE")
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(serializable_state, f, indent=4)
        logger.debug(f"State saved to {path}")

    def execute_tool(self, name: str, *args, **kwargs):
        """
        Executes a registered tool by name.
        """
        if name in self.tools:
            logger.info(f"Agent executing tool: {name}")
            return self.tools[name](*args, **kwargs)
        else:
            logger.error(f"Tool not found: {name}")
            raise KeyError(f"Tool {name} is not registered.")

    def boot(self):
        self.state["status"] = "ONLINE"
        logger.info("AgentCore is now ONLINE.")
