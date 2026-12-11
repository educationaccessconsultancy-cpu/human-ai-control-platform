
"""
Security utilities for HUMAN-AI CONTROL.

Developed by AAMUSH TECHNOLOGIES.
Developer: Dr. James K. Mushi, PhD.
"""

import hashlib
import hmac
import secrets


def generate_secure_token(length: int = 32) -> str:
    """
    Generate a cryptographically secure random token.
    """
    if length < 32:
        raise ValueError(
            "Token length must be at least 32 bytes."
        )

    return secrets.token_urlsafe(length)


def hash_api_key(api_key: str) -> str:
    """
    Hash an API key before storage.

    Plaintext API keys should never be stored in the database.
    """
    if not api_key or len(api_key) < 32:
        raise ValueError("Invalid API key.")

    return hashlib.sha256(
        api_key.encode("utf-8")
    ).hexdigest()


def verify_api_key(
    supplied_key: str,
    stored_hash: str
) -> bool:
    """
    Verify an API key against its stored hash.
    """
    if not supplied_key or not stored_hash:
        return False

    if len(supplied_key) < 32:
        return False

    calculated_hash = hash_api_key(supplied_key)

    return hmac.compare_digest(
        calculated_hash,
        stored_hash
    )
