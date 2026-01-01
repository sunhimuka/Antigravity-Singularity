from abc import ABC, abstractmethod
from typing import Any
import logging

class BaseSwarmAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.logger = logging.getLogger(f"Swarm.{name}")

    @abstractmethod
    def run(self, input_data: Any) -> Any:
        pass
