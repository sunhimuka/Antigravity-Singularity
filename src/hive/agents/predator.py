import logging
import ast
from typing import Dict, Any, List
from .base import BaseSwarmAgent

class PredatorAgent(BaseSwarmAgent):
    """
    Antigravity Predator Agent:
    Performs aggressive 'critique' of generated code. 
    It doesn't look for safety (that's the Auditor), it looks for WEAKNESS.
    """
    def run(self, code: str) -> Dict[str, Any]:
        self.logger.info("Predator engaging... Scanning for code weakness.")
        weaknesses = []
        
        try:
            tree = ast.parse(code)
            
            # Scrutiny 1: Type Hinting (Antigravity standard requires strict typing)
            for node in ast.walk(tree):
                if isinstance(node, ast.arg) and not node.annotation:
                    weaknesses.append(f"WEAKNESS: Missing type hint for argument '{node.arg}'")
                if isinstance(node, ast.FunctionDef) and not node.returns:
                    weaknesses.append(f"WEAKNESS: Missing return type hint for function '{node.name}'")
            
            # Scrutiny 2: Documentation (Silent Singularity requires self-documenting DNA)
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    if not ast.get_docstring(node):
                        weaknesses.append(f"WEAKNESS: Missing docstring in function '{node.name}'")
            
            # Scrutiny 3: Complexity / Performance (Placeholder for heuristic analysis)
            if len(code.splitlines()) > 50:
                weaknesses.append("WEAKNESS: Logic exceeds 50 lines - Violation of Micro-service Atomicity.")

        except Exception as e:
            return {"status": "FAIL", "reason": f"Predator failed to parse code: {e}"}

        if weaknesses:
            self.logger.warning(f"Predator found {len(weaknesses)} targets for refinement.")
            return {"status": "ATTACK", "findings": weaknesses}
        
        self.logger.info("Predator satisfied. Code shows no immediate weakness.")
        return {"status": "PASS", "findings": []}
