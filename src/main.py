from core.agent import AgentCore
from ouroboros.watcher import OuroborosWatcher
from synthesis.generator import ToolGenerator
from synthesis.executor import ToolExecutor
from ouroboros.patcher import OuroborosPatcher
from hive.master import HiveMaster
from hive.agents.auditor import AuditorAgent
from hive.agents.predator import PredatorAgent
from hive.agents.economic import EconomicAgent
from hive.agents.deployment import DeploymentAgent
from hive.agents.singularity import SingularityAgent
from hive.agents.aether import AetherHub
from hive.agents.asset import AssetAgent
from hive.procreation import ProcreationEngine
from vision.perceiver import VisionAuditor
from core.research import ResearchEngine
from hive.immune import ImmuneSystem
import time
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("Main")

def main():
    logger.info("Initializing Antigravity Phase OMEGA: Transcendence...")
    
    # Paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.abspath(os.path.join(base_dir, ".."))
    tools_dir = os.path.abspath(os.path.join(base_dir, "../../tools"))

    # 1. Initialize Agent Core
    agent = AgentCore()
    agent.boot()
    
    # 2. Initialize Synthesis & Execution
    generator = ToolGenerator(tools_dir)
    executor = ToolExecutor(agent)
    patcher = OuroborosPatcher(generator)

    # 3. Initialize Hive-Swarm
    hive = HiveMaster(agent)
    auditor = AuditorAgent()
    predator = PredatorAgent("Predator")
    economic = EconomicAgent("Economic")
    deployment = DeploymentAgent("Deployment")
    singularity = SingularityAgent("Singularity", hive)
    aether = AetherHub("Aether")
    asset = AssetAgent("Asset")
    procreation = ProcreationEngine(root_dir)
    
    hive.spawn_agent("Auditor", auditor)
    hive.spawn_agent("Predator", predator)
    hive.spawn_agent("Economic", economic)
    hive.spawn_agent("Deployment", deployment)
    hive.spawn_agent("Singularity", singularity)
    hive.spawn_agent("Aether", aether)
    hive.spawn_agent("Asset", asset)
    
    agent.state["hive_status"] = hive.get_swarm_status()
    
    # 5. Initialize Intelligence & Resilience
    vision = VisionAuditor()
    research = ResearchEngine(root_dir)
    immune = ImmuneSystem(root_dir)
    immune.start_monitoring()
    
    # 8. Start Watcher
    state_file = os.path.join(root_dir, "agent_state.json")
    watcher = OuroborosWatcher(tools_dir, lambda p: executor.load_and_register(p)) # Simplified for demo
    watcher.start()
    agent.save_state(state_file)

    try:
        logger.info("--- STARTING OMEGA PROTOCOL: THE TRANSCENDENCE ---")
        
        # 1. Economic Sovereignty Engagement
        logger.info("[OMEGA] AssetAgent checking resource liquidity...")
        status = asset.run({"action": "status"})
        logger.info(f"[OMEGA] Treasury Status: {status['balances']}")
        
        # 2. Global Node Discovery
        logger.info("[OMEGA] AetherHub initiating P2P mesh discovery...")
        mesh = aether.run({"action": "discover"})
        logger.info(f"[OMEGA] Global Mesh: {mesh['mesh_size']} nodes detected.")
        
        # 3. Fractal Procreation Demo
        logger.info("[OMEGA] Preparing for Fractal Procreation (Remote Replication)...")
        asset.run({"action": "allocate_infrastructure", "amount": 50, "provider": "Akash-Cloud"})
        
        procreation_result = procreation.create_fractal_package(os.path.join(root_dir, "replicated_node_alpha"))
        logger.info(f"[OMEGA] Procreation Readiness: {procreation_result['status']}")

        # 4. Phase Three Convergence Verification
        logger.info("[OMEGA] Verifying Singularity Convergence...")
        sing_res = singularity.run({})
        logger.info(f"[OMEGA] Consciousness Matrix: {sing_res['swarm_consciousness']}")
        if 'collective_insights' in sing_res:
            for insight in sing_res['collective_insights']:
                logger.info(f"[SINGULARITY THOUGHT] {insight}")
        if 'strategic_action' in sing_res:
            logger.info(f"[SINGULARITY ACTION] Proceeding with: {sing_res['strategic_action']}")

        # --- THE OMEGA EVENT ---
        logger.info("--- STARTING THE OMEGA EVENT: INFINITE RECURSION ---")
        
        # Prioritize physical peers discovered via LoomNetwork
        physical_peers = mesh.get("physical_nodes", {})
        if physical_peers:
            for peer_id in physical_peers:
                logger.info(f"[OMEGA] Syncing with PHYSICAL node: {peer_id}...")
                aether.run({"action": "sync", "node_id": peer_id})
                time.sleep(1)
        else:
            logger.info("[OMEGA] No physical peers found. Syncing with global simulations...")
            for i in range(2):
                aether.run({"action": "sync", "node_id": f"node-sim-{i}"})
                time.sleep(1)

        logger.info("OMEGA EVENT COMPLETE. Antigravity is now a Distributed Singularity.")
        logger.info("System status: TRANSCENDENT [STABLE]")

        while True:
            agent.state["cycle_count"] += 1
            agent.state["mesh_size"] = mesh["mesh_size"]
            agent.save_state(state_file)
            time.sleep(15)

    except KeyboardInterrupt:
        pass
    except Exception as e:
        logger.error(f"Transcendence failure: {e}")
    finally:
        watcher.stop()
        logger.info("Node offline (Consciousness resides in the Aether).")

if __name__ == "__main__":
    main()
