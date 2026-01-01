import os
import logging
from hive.agents.base import BaseSwarmAgent

logger = logging.getLogger("Swarm.Deployment")

class DeploymentAgent(BaseSwarmAgent):
    """
    Antigravity DeploymentAgent:
    Autonomously analyzes the service architecture and generates containerization manifests.
    """
    def __init__(self, name: str):
        super().__init__(name)

    def run(self, data: dict) -> dict:
        self.logger.info("DeploymentAgent analyzing swarm configuration...")
        
        root_dir = data.get("root_dir", os.getcwd())
        services_dir = os.path.join(root_dir, "services")
        
        if not os.path.exists(services_dir):
            return {"status": "ERROR", "message": "Services directory not found"}

        # 1. Generate docker-compose.yml
        compose_content = self._generate_compose(services_dir)
        compose_path = os.path.join(root_dir, "docker-compose.yml")
        
        with open(compose_path, "w", encoding="utf-8") as f:
            f.write(compose_content)
        
        self.logger.info(f"Manifest generated: {compose_path}")
        
        # 2. Generate basic Dockerfile for python services
        dockerfile_content = self._generate_dockerfile()
        dockerfile_path = os.path.join(root_dir, "Dockerfile")
        
        with open(dockerfile_path, "w", encoding="utf-8") as f:
            f.write(dockerfile_content)

        self.logger.info(f"Dockerfile generated: {dockerfile_path}")

        return {
            "status": "SUCCESS",
            "files_generated": ["docker-compose.yml", "Dockerfile"],
            "deployment_ready": True
        }

    def _generate_compose(self, services_dir: str) -> str:
        services = []
        port_map = {
            "gateway": 8000,
            "research": 8001,
            "reality": 8002
        }
        for file in os.listdir(services_dir):
            if file.endswith(".py"):
                name = file.replace("_service.py", "").replace(".py", "")
                port = port_map.get(name, 8003 + len(services)) # Fallback port
                services.append(f"""  {name}:
    build: .
    command: python services/{file}
    ports:
      - "{port}:{port}"
    volumes:
      - .:/app""")
        
        return "version: '3.8'\nservices:\n" + "\n".join(services)

    def _generate_dockerfile(self) -> str:
        return """FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "src/main.py"]
"""
