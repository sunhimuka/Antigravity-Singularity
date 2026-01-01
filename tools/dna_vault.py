import sys
import os
from cryptography.fernet import Fernet

def generate_key():
    """鍵を生成して保存します。"""
    key = Fernet.generate_key()
    with open("dna.key", "wb") as key_file:
        key_file.write(key)
    print("Master key generated and saved as 'dna.key'. KEEP THIS FILE SAFE.")

def encrypt_dna(dna_path, key_path):
    """DNAファイルを暗号化します。"""
    with open(key_path, "rb") as key_file:
        key = key_file.read()
    f = Fernet(key)
    
    with open(dna_path, "rb") as file:
        file_data = file.read()
    
    encrypted_data = f.encrypt(file_data)
    
    with open(dna_path + ".vault", "wb") as file:
        file.write(encrypted_data)
    print(f"DNA successfully encrypted into {dna_path}.vault")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python dna_vault.py [genkey|encrypt]")
        sys.exit(1)
        
    cmd = sys.argv[1]
    dna_file = "system_dna.json"
    key_file = "dna.key"
    
    if cmd == "genkey":
        generate_key()
    elif cmd == "encrypt":
        if not os.path.exists(dna_file):
            print(f"Error: {dna_file} not found.")
        elif not os.path.exists(key_file):
            print(f"Error: {key_file} not found. Run 'genkey' first.")
        else:
            encrypt_dna(dna_file, key_file)
