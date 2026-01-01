import importlib.util
import os
import logging
import sys

logger = logging.getLogger("ToolExecutor")

class ToolExecutor:
    """
    Dynamically loads and executes Python tools from files.
    """
    def __init__(self, agent_core):
        self.agent = agent_core

    def load_and_register(self, file_path: str):
        """
        Loads a python file as a module and registers its 'execute' function to AgentCore.
        """
        tool_name = os.path.splitext(os.path.basename(file_path))[0]
        
        try:
            spec = importlib.util.spec_from_file_location(f"dynamic_tool.{tool_name}", file_path)
            module = importlib.util.module_from_spec(spec)
            sys.modules[f"dynamic_tool.{tool_name}"] = module
            spec.loader.exec_module(module)
            
            if hasattr(module, "execute"):
                self.agent.register_tool(tool_name, module.execute)
                logger.info(f"Successfully loaded and registered tool: {tool_name}")
                return True
            else:
                logger.warning(f"Tool {tool_name} has no 'execute' function.")
                return False
        except Exception as e:
            logger.error(f"Failed to load tool {tool_name}: {e}")
            return False
