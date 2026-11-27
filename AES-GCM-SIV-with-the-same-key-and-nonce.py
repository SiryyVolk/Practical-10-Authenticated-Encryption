from cryptography.hazmat.primitives.ciphers.aead import AESGCMSIV
import os

key = AESGCMSIV.generate_key(bit_length=256)
nonce = os.urandom(12)

aesgcm_siv = AESGCMSIV(key)

plaintext = b"Pay Bob EUR 0100"

ciphertext1 = aesgcm_siv.encrypt(
    nonce, plaintext, None
)

ciphertext2 = aesgcm_siv.encrypt(
    nonce, plaintext, None
)

print("First ciphertext:", ciphertext1.hex())
print("Second ciphertext:", ciphertext2.hex())

print("Identical:", ciphertext1 == ciphertext2)