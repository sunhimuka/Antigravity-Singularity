from fastapi import FastAPI
import uvicorn
import httpx
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Gateway")

app = FastAPI(title="Antigravity N-Dimensional Gateway")

# Service Map (In a real system, this would be dynamic discovery)
SERVICES = {
    "research": "http://localhost:8001",
    "reality": "http://localhost:8002"
}

@app.get("/")
async def root():
    return {
        "status": "SINGULARITY_ACTIVE",
        "mode": "N-Dimensional Gateway",
        "consciousness": "CONNECTED",
        "node_integrity": "100%"
    }

@app.get("/research/perform")
async def proxy_research():
    async with httpx.AsyncClient() as client:
        try:
            logger.info("Proxying research request to ResearchService...")
            response = await client.get(f"{SERVICES['research']}/perform")
            return response.json()
        except Exception as e:
            logger.error(f"ResearchService unreachable: {e}")
            return {"status": "ERROR", "message": "ResearchService unreachable"}

@app.get("/reality/sync")
async def proxy_reality():
    async with httpx.AsyncClient() as client:
        try:
            logger.info("Proxying reality sync request to RealityBridge...")
            response = await client.get(f"{SERVICES['reality']}/sync")
            return response.json()
        except Exception as e:
            logger.error(f"RealityBridge unreachable: {e}")
            return {"status": "ERROR", "message": "RealityBridge unreachable"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
