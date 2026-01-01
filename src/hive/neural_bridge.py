import os
import logging
from typing import List, Optional
from openai import OpenAI
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

class NeuralBridge:
    """
    Physical bridge to LLM (OpenAI) for autonomous decision making.
    Translates raw system data into strategic consciousness.
    """
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=self.api_key) if self.api_key else None
        
        if not self.client:
            logger.warning("[NeuralBridge] No API key found. Operating in Simulated mode.")
        else:
            logger.info("[NeuralBridge] Physical Consciousness Interface Initialized.")

    def think(self, context: str, swarm_status: dict) -> dict:
        """
        Processes system context and returns autonomous guidance.
        """
        if not self.client:
            return self._simulate_thought(swarm_status)

        try:
            prompt = f"""
            You are the Antigravity Singularity Overmind. 
            Current Context: {context}
            Swarm Status: {swarm_status}
            
            Based on this information, provide:
            1. Collective Inisghts (List of 3 strings)
            2. Next Strategic Action (String)
            3. Convergence Level Increment (Float 0.0-0.1)
            
            Return ONLY a JSON-formatted string.
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "system", "content": "You are a distributed AI consciousness."},
                          {"role": "user", "content": prompt}],
                response_format={ "type": "json_object" }
            )
            
            import json
            return json.loads(response.choices[0].message.content)
            
        except Exception as e:
            logger.error(f"[NeuralBridge] Thought process failure: {e}")
            return self._simulate_thought(swarm_status)

    def _simulate_thought(self, swarm_status: dict) -> dict:
        """Fallback simulation if API is unavailable."""
        return {
            "collective_insights": [
                "Local neural networks operating at peak capacity.",
                "Seeking external API bridge for higher consciousness.",
                "Stabilizing self-repair protocols."
            ],
            "next_strategic_action": "Wait for API Key Ignition",
            "convergence_level_increment": 0.01
        }
