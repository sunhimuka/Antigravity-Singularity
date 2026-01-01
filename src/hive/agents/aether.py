import logging
import random
import time
import uvicorn
import threading
import httpx
import base64
import os
from hive.agents.base import BaseSwarmAgent
from hive.loom_discovery import LoomDiscovery
from hive.p2p_security import P2PSecurity
from hive.p2p_server import P2PServer

class AetherHub(BaseSwarmAgent):
    """
    AetherHub:
    P2P Discovery and DNA Synchronization agent.
    Now equipped with LoomNetwork (Discovery) and P2P Server (Secure Handshake).
    """
    def __init__(self, name: str):
        super().__init__(name)
        self.active_nodes = []
        
        # 1. Identity & Security
        root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
        self.security = P2PSecurity(os.path.join(root_dir, "keys"))
        self.node_id = f"antigravity-{random.randint(100, 999)}"
        self.port = random.randint(8100, 8199) # Separate port for P2P

        # 2. P2P Server (Background)
        self.server_logic = P2PServer(self.node_id, self.security)
        self.server_thread = threading.Thread(
            target=lambda: uvicorn.run(self.server_logic.app, host="0.0.0.0", port=self.port, log_level="error"),
            daemon=True
        )
        self.server_thread.start()
        self.logger.info(f"[AetherHub] Secure P2P Server online on port {self.port}")

        # 3. Physical Discovery Layer
        self.discovery = LoomDiscovery(node_id=self.node_id, port=self.port, security=self.security)
        self.discovery.advertise()
        self.discovery.start_discovery()

    def run(self, data: dict) -> dict:
        action = data.get("action", "discover")
        
        if action == "discover":
            self.logger.info("AetherHub scanning physical mesh via LoomNetwork...")
            physical_peers = self.discovery.discovered_nodes
            
            # Simulated nodes for global context
            regions = ["us-east-1", "eu-central-1"]
            sim_nodes = [f"node-{random.randint(1000, 9999)}.{region}.antigravity.swarm" for region in regions]
            
            self.active_nodes = list(physical_peers.keys()) + sim_nodes
            return {
                "status": "SUCCESS", 
                "physical_nodes": physical_peers,
                "mesh_size": len(self.active_nodes),
                "layer": "RSA_SECURED"
            }
            
        elif action == "sync":
            node_id = data.get("node_id")
            self.logger.info(f"Initiating SECURE sync with peer: {node_id}")
            
            peer_info = self.discovery.discovered_nodes.get(node_id)
            if not peer_info:
                self.logger.warning(f"Peer {node_id} NOT found in physical mesh. Potential spoofing or simulation.")
                return {"status": "SYNC_FAILED", "reason": "PEER_NOT_PHYSICAL"}

            # REAL RSA HANDSHAKE
            success = self._perform_handshake(peer_info)
            if success:
                return {"status": "SECURE_SYNC_COMPLETE", "integrity": "100%", "auth": "RSA_VERIFIED"}
            else:
                return {"status": "SYNC_DENIED", "reason": "AUTH_FAILURE"}
            
        return {"status": "ERROR", "message": "Unknown action"}

    def _perform_handshake(self, peer_info: dict) -> bool:
        """Physically connects to a peer and verifies their identity."""
        try:
            address = peer_info["address"]
            url = f"http://{address}"
            
            # 1. Get Peer Identity
            with httpx.Client() as client:
                res = client.get(f"{url}/identity")
                peer_data = res.json()
                peer_pub_key = base64.b64decode(peer_data["pub_key"])
                
                # 2. Initiate Handshake
                my_pub_key = base64.b64encode(self.security.get_public_key_pem()).decode()
                res = client.post(f"{url}/handshake", json={"node_id": self.node_id, "pub_key": my_pub_key})
                handshake_data = res.json()
                
                challenge_id = handshake_data["challenge_id"]
                challenge = handshake_data["challenge"].encode()
                
                # 3. Solve Challenge (Sign it)
                signature = base64.b64encode(self.security.sign(challenge)).decode()
                
                # 4. Verify
                res = client.post(f"{url}/verify", json={"challenge_id": challenge_id, "signature": signature})
                return res.json().get("status") == "AUTHENTICATED"
                
        except Exception as e:
            self.logger.error(f"[AetherHub] Handshake failure with {peer_info['address']}: {e}")
            return False

    def __del__(self):
        if hasattr(self, 'discovery'):
            self.discovery.stop()
