import os
import json
import base64
import zipfile
import io
import time
from typing import Dict, Any

class SystemDNA:
    """
    Antigravity System DNA: Encapsulates the entire system's code and state.
    This allows for replication, mutation, and restoration across environments.
    """
    def __init__(self, root_dir: str):
        self.root_dir = os.path.abspath(root_dir)
        self.version = "ZERO.0.1"

    def serialize(self) -> str:
        """
        Creates a 'DNA Strand' (base64 encoded zip) of the entire codebase.
        """
        buf = io.BytesIO()
        include_dirs = ['src', 'dashboard', 'smart_app_core', 'tools']
        
        with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            for d in include_dirs:
                abs_d = os.path.join(self.root_dir, d)
                if not os.path.exists(abs_d): continue
                
                for root, _, files in os.walk(abs_d):
                    for file in files:
                        if file.endswith('.pyc') or '__pycache__' in root:
                            continue
                        full_path = os.path.join(root, file)
                        rel_path = os.path.relpath(full_path, self.root_dir)
                        zip_file.write(full_path, rel_path)
            
            # Add state files if they exist
            state_files = ['agent_state.json', 'meta/sac_state.json']
            for sf in state_files:
                abs_sf = os.path.join(self.root_dir, sf)
                if os.path.exists(abs_sf):
                    zip_file.write(abs_sf, sf)
                    
        return base64.b64encode(buf.getvalue()).decode('utf-8')

    def save_dna(self, output_path: str):
        dna_strand = self.serialize()
        data = {
            "version": self.version,
            "timestamp": time.time(),
            "origin": os.getenv("COMPUTERNAME", "unknown"),
            "dna": dna_strand
        }
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print(f"[DNA] Strand saved to {output_path}")

    @staticmethod
    def restore_from_dna(dna_file: str, target_dir: str):
        """
        Restores (Replicates) a system from a DNA strand.
        """
        with open(dna_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        dna_bytes = base64.b64decode(data['dna'])
        buf = io.BytesIO(dna_bytes)
        
        if not os.path.exists(target_dir):
            os.makedirs(target_dir)
            
        with zipfile.ZipFile(buf, 'r') as zip_ref:
            zip_ref.extractall(target_dir)
        print(f"[DNA] System restored/replicated to {target_dir}")

if __name__ == "__main__":
    # Test DNA capture
    root = os.path.join(os.path.dirname(__file__), "../..")
    dna = SystemDNA(root)
    dna.save_dna(os.path.join(root, "system_dna.json"))
