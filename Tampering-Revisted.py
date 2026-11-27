from cryptography.hazmat.primitives.ciphers.aead import (
    ChaCha20Poly1305
)

key = bytes(
    "onlyaliceandbobshouldholdthiskey",
    "utf-8"
)

nonce = bytes.fromhex(
    "4d2f8a1c93e05b7d6e1a2b3c"
)

ciphertext = bytes.fromhex(
    "01b0feaa176eedb3"
    "a01fc1dfd455a5d4"
    "a69503d42b4d39bb"
    "d5e848ec0de84dd8"
)

original = b"Pay Bob EUR 0100"
modified = b"Pay Eve EUR 9900"

# Separate the ciphertext and authentication tag
encrypted_message = bytearray(ciphertext[:-16])
tag = ciphertext[-16:]

# Modify the ciphertext using XOR differences
for i in range(len(original)):
    encrypted_message[i] ^= original[i] ^ modified[i]

# Reattach the original tag
modified_ciphertext = bytes(encrypted_message) + tag

chacha = ChaCha20Poly1305(key)

try:
    plaintext = chacha.decrypt(
        nonce,
        modified_ciphertext,
        None
    )

    print(plaintext.decode())

except Exception as e:
    print(type(e).__name__)