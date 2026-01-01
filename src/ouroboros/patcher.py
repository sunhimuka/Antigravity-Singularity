import logging
import traceback
import sys
import os

logger = logging.getLogger("OuroborosPatcher")

class OuroborosPatcher:
    """
    Analyzes failures and attempts to patch generated tools.
    In a real-world scenario, this would use LLM to fix the code.
    For this 'Reactor' demo, it uses deterministic rules to 'heal' common issues.
    """
    def __init__(self, generator):
        self.generator = generator

    def analyze_and_patch(self, tool_name: str, error: Exception):
        """
        Takes the error and the tool name, and attempts to regenerate a fixed version.
        """
        tb = traceback.format_exc()
        logger.warning(f"Ouroboros Patcher analyzing failure in '{tool_name}':\n{tb}")

        # Deterministic 'Healing' for the Chaos Demo
        if isinstance(error, ZeroDivisionError):
            logger.info("Detected ZeroDivisionError. Applying 'Safe Math' patch...")
            fixed_logic = """
if args[1] == 0:
    return 'Error: Division by zero avoided!'
result = args[0] / args[1]
return f'Safe division result: {result}'
"""
            self.generator.generate(tool_name, fixed_logic)
            return True
        
        elif "calculator" in tool_name and isinstance(error, (IndexError, TypeError)):
            logger.info("Detected input error. Applying 'Robust Calculator' patch...")
            fixed_logic = """
if len(args) < 2:
    return 'Error: Not enough arguments'
try:
    result = float(args[0]) + float(args[1])
    return f'Robust calculation result: {result}'
except (ValueError, TypeError):
    return f'Error: Invalid inputs {args}'
"""
            self.generator.generate(tool_name, fixed_logic)
            return True

        logger.error(f"Patcher could not identify a fix for: {type(error).__name__}")
        return False
