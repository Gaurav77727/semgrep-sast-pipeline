"""Small sample module that follows the secure patterns the custom rules enforce."""
import hashlib
import subprocess


def list_directory(path: str) -> str:
    """Run `ls` without invoking a shell."""
    result = subprocess.run(["ls", path], check=True, capture_output=True, text=True)
    return result.stdout


def checksum(data: bytes) -> str:
    """Return a SHA-256 checksum."""
    return hashlib.sha256(data).hexdigest()
