import os
import logging
from typing import Dict, Any, Type
from .agents.base import BaseSwarmAgent

logger = logging.getLogger("SwarmGenerator")

AGENT_TEMPLATE = """
import logging
from typing import Any, Dict
from hive.agents.base import BaseSwarmAgent

class {class_name}(BaseSwarmAgent):
    def __init__(self, name: str):
        super().__init__(name)
        self.logger = logging.getLogger(f"Swarm.{{name}}")

    def run(self, input_data: Any) -> Dict[str, Any]:
        self.logger.info(f"Specialized Agent {class_name} executing...")
        # --- AUTONOMOUS LOGIC START ---
        {logic}
        # --- AUTONOMOUS LOGIC END ---
        return {{"status": "SUCCESS", "result": "Task completed by {class_name}"}}
"""

class SwarmGenerator:
    """
    Antigravity Swarm Generator:
    Synthesizes new specialized agent classes autonomously.
    """
    def __init__(self, agents_dir: str):
        self.agents_dir = os.path.abspath(agents_dir)
        if not os.path.exists(self.agents_dir):
            os.makedirs(self.agents_dir)

    def generate_agent(self, name: str, logic: str) -> str:
        class_name = f"{name.capitalize()}Agent"
        filename = f"{name.lower()}.py"
        file_path = os.path.join(self.agents_dir, filename)
        
        content = AGENT_TEMPLATE.format(class_name=class_name, logic=logic)
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
            
        logger.info(f"[Swarm] Synthesized specialized agent: {class_name} at {file_path}")
        return file_path

    def load_agent_class(self, file_path: str, class_name: str):
        import importlib.util
        spec = importlib.util.spec_from_file_location(class_name, file_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return getattr(module, class_name)
