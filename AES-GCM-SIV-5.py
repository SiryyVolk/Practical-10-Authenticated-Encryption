from cryptography.hazmat.primitives.ciphers.aead import AESGCMSIV
import os

key = AESGCMSIV.generate_key(bit_length=256)
nonce = os.urandom(12)

aesgcm_siv = AESGCMSIV(key)

plaintext1 = b"Pay Bob EUR 0100"
plaintext2 = b"Pay Eve EUR 9900"

ciphertext1 = aesgcm_siv.encrypt(
    nonce, plaintext1, None
)

ciphertext2 = aesgcm_siv.encrypt(
    nonce, plaintext2, None
)

c1 = ciphertext1[:-16]
c2 = ciphertext2[:-16]

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

ciphertext_xor = xor_bytes(c1, c2)
plaintext_xor = xor_bytes(plaintext1, plaintext2)

print("Ciphertext XOR:", ciphertext_xor.hex())
print("Plaintext XOR: ", plaintext_xor.hex())

print("Are they equal?", ciphertext_xor == plaintext_xor)