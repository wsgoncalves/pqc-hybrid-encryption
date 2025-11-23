import os, base64, json, hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from .openssl_utils import b64encode

class HybridEncryptor:
    def __init__(self, policy):
        self.kem = policy.get("kem", "Kyber768")
        self.dh = policy.get("dh", "X25519")
        self.symmetric = policy.get("symmetric", "AES-256-GCM")
        os.makedirs("keys", exist_ok=True)

    def generate_keys_simulated(self):
        # aqui criaremos os arquivo de "chaves públicas"
        open("keys/pqc_pub.pem", "w").write("SIMULATED_PQC_PUBLIC_KEY")
        open("keys/dh_pub.pem", "w").write("SIMULATED_DH_PUBLIC_KEY")

    def encapsulate_pqc_simulated(self):
        # devolve um "ciphertext" simulado (bytes)
        return b"SIMULATED_KEM_CIPHERTEXT"

    def derive_shared_key(self, kem_secret: bytes, dh_secret: bytes):
        # junta eles e faz hash para obter uma chave de 32 bytes
        return hashlib.sha256(kem_secret + dh_secret).digest()

    def aes_gcm_encrypt(self, plaintext: str, key: bytes):
        aesgcm = AESGCM(key)
        iv = os.urandom(12)
        ct = aesgcm.encrypt(iv, plaintext.encode(), None)
        return ct, iv

    def encrypt(self, plaintext: str):
        self.generate_keys_simulated()
        kem_ct = self.encapsulate_pqc_simulated()
        # Segredo simulado (que vem do KEM e DH)
        kem_secret = hashlib.sha256(kem_ct).digest()
        dh_secret = hashlib.sha256(b"SIMULATED_DH_SECRET").digest()
        key = self.derive_shared_key(kem_secret, dh_secret)
        ciphertext, iv = self.aes_gcm_encrypt(plaintext, key)
        return {
            "ciphertext": b64encode(ciphertext),
            "nonce": b64encode(iv),
            "kem_ciphertext": b64encode(kem_ct),
            "public_keys": {
                "pqc": open("keys/pqc_pub.pem").read(),
                "dh": open("keys/dh_pub.pem").read()
            }
        }
