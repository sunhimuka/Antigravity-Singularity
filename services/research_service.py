from fastapi import FastAPI
import uvicorn
import logging
import os
import sys

# Add root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.core.research import ResearchEngine

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("ResearchService")

app = FastAPI(title="Antigravity Research Service")
# Root is one level up from services/
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
research_engine = ResearchEngine(root_dir)

@app.get("/")
async def root():
    return {"status": "ONLINE", "service": "Research"}

@app.get("/perform")
async def perform_research():
    logger.info("Performing autonomous research cycle...")
    idea = research_engine.perform_research()
    return {"status": "SUCCESS", "idea": idea}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
