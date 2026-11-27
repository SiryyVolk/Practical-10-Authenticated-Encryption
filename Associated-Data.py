import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(key)

# Eve's salary: row 12
nonce_eve = os.urandom(12)

cipher_eve = aesgcm.encrypt(
    nonce_eve,
    b"EUR 42000",
    None
)

# Manager's salary: row 7
nonce_manager = os.urandom(12)

cipher_manager = aesgcm.encrypt(
    nonce_manager,
    b"EUR 98000",
    None
)

# Eve copies the manager's ciphertext and nonce
eve_row_cipher = cipher_manager
eve_row_nonce = nonce_manager

# Decrypt Eve's row
result = aesgcm.decrypt(
    eve_row_nonce,
    eve_row_cipher,
    None 
)

print(result.decode())
