import os
import hashlib
import time
import logging
import threading
from typing import Dict, List
from core.dna import SystemDNA

logger = logging.getLogger("ImmuneSystem")

class ImmuneSystem:
    """
    Antigravity Immune System:
    Monitors core file integrity and triggers Ouroboros restoration from DNA if corruption is detected.
    """
    def __init__(self, root_dir: str):
        self.root_dir = os.path.abspath(root_dir)
        self.dna = SystemDNA(self.root_dir)
        self.fingerprints: Dict[str, str] = {}
        self.should_run = True
        self.interval = 10 # Seconds between scans
        
        # Files critical for system survival
        self.critical_paths = [
            'src/core/agent.py',
            'src/core/dna.py',
            'src/main.py',
            'smart_app_core/api/main.py'
        ]

    def _calculate_hash(self, path: str) -> str:
        if not os.path.exists(path):
            return "MISSING"
        sha256 = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                sha256.update(chunk)
        return sha256.hexdigest()

    def initialize_fingerprints(self):
        logger.info("[Immune] Initializing system fingerprints...")
        for path in self.critical_paths:
            abs_path = os.path.join(self.root_dir, path)
            self.fingerprints[path] = self._calculate_hash(abs_path)
        logger.info(f"[Immune] {len(self.fingerprints)} critical components registered.")

    def scan_and_heal(self):
        corrupted = []
        for path, expected_hash in self.fingerprints.items():
            abs_path = os.path.join(self.root_dir, path)
            current_hash = self._calculate_hash(abs_path)
            
            if current_hash != expected_hash:
                logger.error(f"[Immune] INTEGRITY BREACH: {path} is corrupted or missing!")
                corrupted.append(path)
        
        if corrupted:
            self.trigger_restoration(corrupted)

    def trigger_restoration(self, corrupted: List[str]):
        logger.warning(f"[Immune] Triggering Ouroboros Restoration for: {corrupted}")
        dna_path = os.path.join(self.root_dir, "system_dna.json")
        if os.path.exists(dna_path):
            self.dna.restore_from_dna(dna_path, self.root_dir)
            logger.info("[Immune] Restoration complete. Re-verifying.")
            self.initialize_fingerprints()
        else:
            logger.critical("[Immune] FATAL: DNA Strand missing! Cannot heal.")

    def start_monitoring(self):
        def monitor_loop():
            self.initialize_fingerprints()
            while self.should_run:
                self.scan_and_heal()
                time.sleep(self.interval)
        
        thread = threading.Thread(target=monitor_loop, daemon=True)
        thread.start()
        logger.info("[Immune] Active monitoring started in background thread.")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    root = os.path.join(os.path.dirname(__file__), "../..")
    immune = ImmuneSystem(root)
    immune.start_monitoring()
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt:
        immune.should_run = False
