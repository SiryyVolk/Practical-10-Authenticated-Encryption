from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = bytes("averylongkeymakesforaverygoodkey", "utf-8")

nonce = bytes.fromhex(
    "9f3c1a7e5b2d4c8e0a6f1b3d"
)

associated_data = bytes("practical-10", "utf-8")

ciphertext = bytes.fromhex(
    "d61d3e89124346bd"
    "5f3aa75616de95c7"
    "5984102041a44d1c"
    "96ba3b77f8c7ec68"
    "3e5d125e19714025"
    "b5d4d88026dbed55"
    "a4c418ad2a38e0"
)

aesgcm = AESGCM(key)

plaintext = aesgcm.decrypt(
    nonce,
    ciphertext,
    associated_data
)

print("Plaintext:", plaintext.decode("utf-8"))