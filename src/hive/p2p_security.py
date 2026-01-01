import os
import logging
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding

logger = logging.getLogger(__name__)

class P2PSecurity:
    """
    Handles node identity and secure handshakes for P2P communication.
    Uses RSA for identity verification and signing.
    """
    def __init__(self, key_dir: str):
        self.key_dir = key_dir
        self.priv_path = os.path.join(key_dir, "node_id.key")
        self.pub_path = os.path.join(key_dir, "node_id.pub")
        self.private_key = None
        self.public_key = None
        
        if not os.path.exists(key_dir):
            os.makedirs(key_dir)
            
        self._load_or_generate_keys()

    def _load_or_generate_keys(self):
        if os.path.exists(self.priv_path):
            try:
                with open(self.priv_path, "rb") as f:
                    self.private_key = serialization.load_pem_private_key(f.read(), password=None)
                self.public_key = self.private_key.public_key()
                logger.info("[P2PSecurity] Node identity loaded from disk.")
            except Exception as e:
                logger.error(f"[P2PSecurity] Failed to load keys: {e}. Generating new ones.")
                self._generate_keys()
        else:
            self._generate_keys()

    def _generate_keys(self):
        logger.info("[P2PSecurity] Generating new RSA node identity...")
        self.private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        self.public_key = self.private_key.public_key()
        
        with open(self.priv_path, "wb") as f:
            f.write(self.private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption()
            ))
            
        with open(self.pub_path, "wb") as f:
            f.write(self.public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            ))
        logger.info("[P2PSecurity] Node identity keys saved.")

    def get_public_key_pem(self) -> bytes:
        return self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

    def sign(self, message: bytes) -> bytes:
        return self.private_key.sign(
            message,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256()
        )

    def verify(self, pub_key_pem: bytes, message: bytes, signature: bytes) -> bool:
        try:
            pub_key = serialization.load_pem_public_key(pub_key_pem)
            pub_key.verify(
                signature,
                message,
                padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
                hashes.SHA256()
            )
            return True
        except Exception:
            return False

    def encrypt_data(self, data: bytes, aes_key: bytes) -> bytes:
        """Symmetric encryption for data payloads."""
        from cryptography.fernet import Fernet
        f = Fernet(aes_key)
        return f.encrypt(data)

    def decrypt_data(self, encrypted_data: bytes, aes_key: bytes) -> bytes:
        """Symmetric decryption for data payloads."""
        from cryptography.fernet import Fernet
        f = Fernet(aes_key)
        return f.decrypt(encrypted_data)
