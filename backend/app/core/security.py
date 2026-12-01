"""
Cryptographic Security, Password Hashing & JWT Token Architecture
Utilizes PBKDF2-HMAC-SHA256 (600,000 rounds) for NIST-compliant password hashing
and HS256 JWT tokens for stateless session management.
"""

import os
import hashlib
import hmac
import base64
import json
import time
from typing import Dict, Any, Optional
from .config import settings


def hash_password(password: str) -> str:
    """
    Hashes a password with a cryptographically secure random 16-byte salt
    using PBKDF2-HMAC-SHA256 (600,000 iterations).
    Format: salt$hash
    """
    salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )
    salt_b64 = base64.b64encode(salt).decode("utf-8")
    key_b64 = base64.b64encode(key).decode("utf-8")
    return f"{salt_b64}${key_b64}"


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifies a plain password against the stored salt$hash in constant time.
    """
    try:
        salt_b64, key_b64 = hashed_password.split("$")
        salt = base64.b64decode(salt_b64.encode("utf-8"))
        expected_key = base64.b64decode(key_b64.encode("utf-8"))
        candidate_key = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt,
            600000
        )
        return hmac.compare_digest(expected_key, candidate_key)
    except Exception:
        return False


def create_access_token(data: Dict[str, Any], expires_delta_seconds: Optional[int] = None) -> str:
    """
    Generates a cryptographically signed HS256 JWT token.
    Works natively with standard library or PyJWT.
    """
    to_encode = data.copy()
    expire_time = int(time.time()) + (expires_delta_seconds or (settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60))
    to_encode.update({"exp": expire_time, "iat": int(time.time())})

    header = {"alg": "HS256", "typ": "JWT"}
    header_b64 = base64.urlsafe_b64encode(json.dumps(header).encode("utf-8")).rstrip(b"=").decode("utf-8")
    payload_b64 = base64.urlsafe_b64encode(json.dumps(to_encode).encode("utf-8")).rstrip(b"=").decode("utf-8")

    signature_input = f"{header_b64}.{payload_b64}".encode("utf-8")
    signature = hmac.new(settings.SECRET_KEY.encode("utf-8"), signature_input, hashlib.sha256).digest()
    sig_b64 = base64.urlsafe_b64encode(signature).rstrip(b"=").decode("utf-8")

    return f"{header_b64}.{payload_b64}.{sig_b64}"


def decode_access_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Verifies token signature and checks expiration in constant time.
    """
    try:
        parts = token.split(".")
        if len(parts) != 3:
            return None
        header_b64, payload_b64, sig_b64 = parts
        
        # Verify signature
        signature_input = f"{header_b64}.{payload_b64}".encode("utf-8")
        expected_sig = hmac.new(settings.SECRET_KEY.encode("utf-8"), signature_input, hashlib.sha256).digest()
        
        # Pad base64
        rem = len(sig_b64) % 4
        padded_sig = sig_b64 + "=" * (4 - rem) if rem else sig_b64
        actual_sig = base64.urlsafe_b64decode(padded_sig.encode("utf-8"))

        if not hmac.compare_digest(expected_sig, actual_sig):
            return None

        # Decode payload
        rem_p = len(payload_b64) % 4
        padded_payload = payload_b64 + "=" * (4 - rem_p) if rem_p else payload_b64
        payload_data = json.loads(base64.urlsafe_b64decode(padded_payload.encode("utf-8")).decode("utf-8"))

        # Verify expiration
        if payload_data.get("exp", 0) < int(time.time()):
            return None

        return payload_data
    except Exception:
        return None

