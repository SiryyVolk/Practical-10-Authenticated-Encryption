import os
import time

from cryptography.hazmat.primitives.ciphers.aead import (
    AESGCM,
    ChaCha20Poly1305
)

from cryptography.hazmat.primitives.ciphers import (
    Cipher,
    algorithms
)

# Generate 10 MB of random plaintext
plaintext = os.urandom(10_000_000)

# Generate keys
aes_key = AESGCM.generate_key(bit_length=256)
chacha_key = ChaCha20Poly1305.generate_key()

# Generate fresh 12-byte nonces
aes_nonce = os.urandom(12)
chacha_nonce = os.urandom(12)

# AES-GCM benchmark
aesgcm = AESGCM(aes_key)

start = time.perf_counter()

aes_ciphertext = aesgcm.encrypt(
    aes_nonce, plaintext, None
)

aes_time = time.perf_counter() - start

# ChaCha20-Poly1305 benchmark
chacha = ChaCha20Poly1305(chacha_key)

start = time.perf_counter()

chacha_ciphertext = chacha.encrypt(
    chacha_nonce, plaintext, None
)

chacha_time = time.perf_counter() - start

# Raw ChaCha20 benchmark
raw_key = os.urandom(32)

# Raw ChaCha20 requires a 16-byte nonce:
# 4-byte counter followed by a 12-byte nonce.
raw_nonce = b"\x00\x00\x00\x00" + os.urandom(12)

cipher = Cipher(
    algorithms.ChaCha20(raw_key, raw_nonce),
    mode=None
)

encryptor = cipher.encryptor()

start = time.perf_counter()

raw_ciphertext = (
    encryptor.update(plaintext) + encryptor.finalize()
)

raw_time = time.perf_counter() - start

# Display results
print("AES-GCM:", aes_time, "seconds")
print("ChaCha20-Poly1305:", chacha_time, "seconds")
print("Raw ChaCha20:", raw_time, "seconds")