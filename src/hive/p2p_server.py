import logging
import uuid
import base64
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from hive.p2p_security import P2PSecurity

logger = logging.getLogger(__name__)

class HandshakeRequest(BaseModel):
    node_id: str
    pub_key: str

class ChallengeResponse(BaseModel):
    challenge_id: str
    signature: str

class P2PServer:
    """
    FastAPI-based server for secure P2P handshakes and data exchange.
    """
    def __init__(self, node_id: str, security: P2PSecurity):
        self.app = FastAPI()
        self.node_id = node_id
        self.security = security
        self.active_challenges = {}
        
        self._setup_routes()

    def _setup_routes(self):
        @self.app.get("/identity")
        async def get_identity():
            return {
                "node_id": self.node_id,
                "pub_key": base64.b64encode(self.security.get_public_key_pem()).decode()
            }

        @self.app.post("/handshake")
        async def handshake(req: HandshakeRequest):
            """Initiates a challenge to the connecting peer."""
            challenge = str(uuid.uuid4())
            challenge_id = str(uuid.uuid4())
            self.active_challenges[challenge_id] = {
                "challenge": challenge,
                "peer_pub_key": base64.b64decode(req.pub_key)
            }
            return {"challenge_id": challenge_id, "challenge": challenge}

        @self.app.post("/verify")
        async def verify(res: ChallengeResponse):
            """Verifies the peer's signature of the challenge."""
            data = self.active_challenges.get(res.challenge_id)
            if not data:
                raise HTTPException(status_code=400, detail="Invalid challenge ID")
            
            signature = base64.b64decode(res.signature)
            challenge = data["challenge"].encode()
            
            if self.security.verify(data["peer_pub_key"], challenge, signature):
                logger.info(f"[P2PServer] Peer authentication SUCCESS.")
                return {"status": "AUTHENTICATED", "token": "SECURE_SESSION_ALPHA"}
            else:
                logger.warning("[P2PServer] Peer authentication FAILED.")
                raise HTTPException(status_code=401, detail="Authentication failed")
