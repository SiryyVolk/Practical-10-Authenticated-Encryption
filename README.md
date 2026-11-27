# Practical 10: Authenticated Encryption

This repository contains Python experiments from the SETU Cryptography practical on authenticated encryption. The programs demonstrate AES-GCM, ChaCha20-Poly1305, associated data, ciphertext tampering, nonce reuse, and AES-GCM-SIV.

## Requirements


Install or upgrade the dependency with:

```bash
python -m pip install --upgrade cryptography
```

## Running the programs

Run each experiment from the repository directory:

```bash
python AES-GCM.py
python ChaCha20-Poly1305.py
python Tampering-Revisted.py
python Associated-Data.py
python Associated-Data-Repeat-using-row-number-as-associated-data.py
python AES-GCM-5.py
python AES-GCM-SIV-5.py
python AES-GCM-SIV-with-the-same-key-and-nonce.py
```

Each script is intended to be read alongside the corresponding section below. The scripts use fresh random keys and nonces only where the original practical specifies that they should be generated.

## 1. AES-GCM

AES-GCM provides both confidentiality and integrity. Its `encrypt()` method returns the ciphertext followed by a 16-byte authentication tag; `decrypt()` verifies the tag before returning plaintext.

The supplied ciphertext decrypts with the supplied key and nonce and the associated data `practical-10` to:

```text
You should always use encrypt-then-MAC.
```

The ciphertext is 55 bytes:

- 39-byte plaintext
- 16-byte authentication tag

Changing the associated data to `practical-11`, removing the last byte, or changing the key, nonce, ciphertext, or tag causes `cryptography.exceptions.InvalidTag`. Associated data is authenticated but not encrypted.

Relevant script: [`AES-GCM.py`](./AES-GCM.py)

## 2. ChaCha20-Poly1305

[`ChaCha20-Poly1305.py`](./ChaCha20-Poly1305.py) benchmarks:

- AES-GCM
- ChaCha20-Poly1305
- Raw ChaCha20

The benchmark uses 10 MB of random plaintext and `time.perf_counter()`. Exact timings vary with the processor and `cryptography` implementation.

- AES-GCM is often fastest on processors with AES hardware instructions.
- ChaCha20-Poly1305 is usually efficient in software and may be faster on devices without AES instructions.
- Raw ChaCha20 may be faster than ChaCha20-Poly1305 because it does not calculate or verify an authentication tag.
- Authentication adds work and, for these AEAD ciphers, a 16-byte tag to the encrypted output.

Record the timings from the machine used for the experiment rather than assuming fixed values.

## 3. Tampering

In [`Tampering-Revisted.py`](./Tampering-Revisted.py), Eve XORs the known plaintext difference into the ciphertext to change:

```text
Pay Bob EUR 0100
```

into:

```text
Pay Eve EUR 9900
```

The modified ciphertext retains the original authentication tag. Decryption raises `InvalidTag`, so the modified plaintext is not returned.

Eve cannot compute a valid replacement tag because Poly1305 requires a secret authentication key derived from the ChaCha20 key and nonce. The bank learns only that authentication failed; it cannot determine from the exception alone which input was changed.

This is the main advantage over raw ChaCha20, which allows the ciphertext manipulation to succeed.

## 4. Associated data

Associated data binds authenticated plaintext to its intended context while remaining visible and unencrypted.

### Without associated data

[`Associated-Data.py`](./Associated-Data.py) encrypts Eve's EUR 42000 salary and a manager's EUR 98000 salary under the same key. Copying the manager's ciphertext and nonce into Eve's row succeeds because neither ciphertext is bound to a row.

### With the row number

[`Associated-Data-Repeat-using-row-number-as-associated-data.py`](./Associated-Data-Repeat-using-row-number-as-associated-data.py) uses values such as `row:12` and `row:7` as associated data. Copying the manager's ciphertext into Eve's row now raises `InvalidTag`, because the ciphertext was authenticated with `row:7`, while Eve's row supplies `row:12`.

A database could also authenticate additional stable context, such as employee ID, department, company ID, table name, record version, creation date, or currency. Associated data should be non-secret data that defines where and in what context the ciphertext belongs.

## 5. AES-GCM-SIV

AES-GCM-SIV is nonce-misuse-resistant. It derives a synthetic IV from the key, nonce, associated data, and complete plaintext, then uses that value to initialise counter-mode encryption.

### Repeated nonce with AES-GCM

[`AES-GCM-5.py`](./AES-GCM-5.py) encrypts two different plaintexts with the same key and nonce. XORing the ciphertext blocks produces the XOR of the plaintexts because both messages use the same AES-GCM keystream:

```text
C1 XOR C2 = P1 XOR P2
```

This is the Many-Time Pad problem.

### Repeated nonce with AES-GCM-SIV

[`AES-GCM-SIV-5.py`](./AES-GCM-SIV-5.py) repeats the XOR experiment with AES-GCM-SIV. Different plaintexts produce different synthetic IVs and therefore different keystreams, so ciphertext XOR does not reveal plaintext XOR.

### Encrypting the same plaintext twice

[`AES-GCM-SIV-with-the-same-key-and-nonce.py`](./AES-GCM-SIV-with-the-same-key-and-nonce.py) demonstrates that AES-GCM-SIV is deterministic for the same key, nonce, plaintext, and associated data. Eve learns only that the two messages are identical; she does not learn the plaintext itself.

Repeated identical messages may reveal equality patterns, but this is substantially safer than AES-GCM's same-key/same-nonce many-time-pad failure.

### Streaming and large files

AES-GCM can begin emitting a ciphertext block after reading the corresponding plaintext block. AES-GCM-SIV must read the complete plaintext before it can derive the synthetic IV and produce the first ciphertext block.

Consequently, AES-GCM-SIV may require buffering a complete large file or message, increasing memory or temporary storage requirements and latency. It is therefore less suitable for immediate piece-by-piece streaming.

## Security summary

| Algorithm | Confidentiality | Integrity/authentication | Same-nonce reuse |
| --- | --- | --- | --- |
| AES-GCM | Yes | Yes | Dangerous |
| Raw ChaCha20 | Yes | No | Dangerous |
| ChaCha20-Poly1305 | Yes | Yes | Unsafe |
| AES-GCM-SIV | Yes | Yes | Misuse-resistant, but reuse should still be avoided |

In real applications:

- Prefer a nonce generated correctly by the library or protocol, and never reuse a nonce for AES-GCM under the same key.
- Use authenticated encryption rather than implementing encryption and authentication separately.
- Bind ciphertext to relevant context using associated data.
- Do not treat authentication failure as a source of extra plaintext information.