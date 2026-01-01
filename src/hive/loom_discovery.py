import logging
import socket
import base64
from zeroconf import IPVersion, ServiceInfo, Zeroconf, ServiceBrowser
from hive.p2p_security import P2PSecurity

logger = logging.getLogger(__name__)

class LoomDiscovery:
    """
    Physical P2P discovery layer using mDNS/zeroconf.
    Enables nodes to find each other on the local network without a central server.
    """
    def __init__(self, node_id: str, port: int, security: P2PSecurity):
        self.node_id = node_id
        self.port = port
        self.security = security
        self.type = "_antigravity._tcp.local."
        self.zeroconf = Zeroconf(ip_version=IPVersion.V4Only)
        self.discovered_nodes = {}

    def advertise(self):
        """Broadcasts this node's presence with its public key fingerprint."""
        try:
            local_ip = socket.gethostbyname(socket.gethostname())
            # For mDNS, we use a fingerprint or short ID to keep properties small
            pub_key_pem = self.security.get_public_key_pem()
            # We'll just send the first part for discovery, full exchange happens later
            pub_sample = base64.b64encode(pub_key_pem[:100]).decode()
            
            info = ServiceInfo(
                self.type,
                f"{self.node_id}.{self.type}",
                addresses=[socket.inet_aton(local_ip)],
                port=self.port,
                properties={
                    "version": "1.1", 
                    "status": "SECURE_LOCKED",
                    "pub_sample": pub_sample
                },
                server=f"{self.node_id}.local.",
            )
            self.zeroconf.register_service(info)
            logger.info(f"[LoomNetwork] Advertising SECURE node: {self.node_id} at {local_ip}:{self.port}")
        except Exception as e:
            logger.error(f"[LoomNetwork] Failed to advertise: {e}")

    def start_discovery(self):
        """Starts browsing for other Antigravity nodes."""
        logger.info("[LoomNetwork] Initiating physical peer discovery...")
        self.browser = ServiceBrowser(self.zeroconf, self.type, self)

    def add_service(self, zc: Zeroconf, type_: str, name: str):
        info = zc.get_service_info(type_, name)
        if info:
            address = socket.inet_ntoa(info.addresses[0])
            node_name = name.split(".")[0]
            if node_name != self.node_id:
                props = {k.decode() if isinstance(k, bytes) else k: v.decode() if isinstance(v, bytes) else v 
                         for k, v in info.properties.items()}
                
                self.discovered_nodes[node_name] = {
                    "address": f"{address}:{info.port}",
                    "pub_sample": props.get("pub_sample"),
                    "status": props.get("status")
                }
                logger.info(f"[LoomNetwork] Secure peer discovered: {node_name} at {address}:{info.port}")

    def remove_service(self, zc: Zeroconf, type_: str, name: str):
        node_name = name.split(".")[0]
        if node_name in self.discovered_nodes:
            del self.discovered_nodes[node_name]
            logger.info(f"[LoomNetwork] Peer offline: {node_name}")
            
    def update_service(self, zc: Zeroconf, type_: str, name: str):
        pass

    def stop(self):
        self.zeroconf.unregister_all_services()
        self.zeroconf.close()
        logger.info("[LoomNetwork] Discovery layer deactivated.")
