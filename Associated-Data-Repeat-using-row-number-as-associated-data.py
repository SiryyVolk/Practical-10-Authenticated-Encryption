import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(key)

# Eve's row
nonce_eve = os.urandom(12)

cipher_eve = aesgcm.encrypt(
    nonce_eve,
    b"EUR 42000",
    b"row:12"
)

# Manager's row
nonce_manager = os.urandom(12)

cipher_manager = aesgcm.encrypt(
    nonce_manager,
    b"EUR 98000",
    b"row:7"
)

# Eve copies the manager's ciphertext and nonce
eve_row_cipher = cipher_manager
eve_row_nonce = nonce_manager

# Attempt to decrypt using Eve's row number
try:
    result = aesgcm.decrypt(
        eve_row_nonce,
        eve_row_cipher,
        b"row:12"
    )

    print(result.decode())

except Exception as e:
    print(type(e).__name__)