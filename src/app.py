"""Small sample module that follows secure coding practices."""
import hashlib
import secrets


def checksum(data: bytes) -> str:
    """Return a SHA-256 checksum."""
    return hashlib.sha256(data).hexdigest()


def new_token(length: int = 32) -> str:
    """Return a cryptographically secure random URL-safe token."""
    return secrets.token_urlsafe(length)
