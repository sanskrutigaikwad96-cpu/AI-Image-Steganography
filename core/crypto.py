import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

from config.settings import (
    PBKDF2_ITERATIONS,
    SALT_SIZE,
    NONCE_SIZE
)


def derive_key(password: str, salt: bytes) -> bytes:
    """Convert a user password into a 256-bit AES key."""

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=PBKDF2_ITERATIONS
    )

    return kdf.derive(password.encode("utf-8"))


def encrypt_message(message: str | bytes, password: str) -> bytes:
    """Encrypt plaintext or raw bytes using AES-256-GCM."""

    if isinstance(message, str):
        plaintext = message.encode("utf-8")
    else:
        plaintext = message

    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)

    key = derive_key(password, salt)
    aes = AESGCM(key)

    ciphertext = aes.encrypt(
        nonce,
        plaintext,
        None
    )

    return salt + nonce + ciphertext


def decrypt_message(payload: bytes, password: str, decode: bool = True):
    """Decrypt AES-256-GCM payload."""

    salt = payload[:SALT_SIZE]
    nonce = payload[SALT_SIZE:SALT_SIZE + NONCE_SIZE]
    ciphertext = payload[SALT_SIZE + NONCE_SIZE:]

    key = derive_key(password, salt)
    aes = AESGCM(key)

    plaintext = aes.decrypt(
        nonce,
        ciphertext,
        None
    )

    if decode:
        try:
            return plaintext.decode("utf-8")
        except UnicodeDecodeError:
            return plaintext

    return plaintext
