import hashlib
import os

# hashing

def sha256_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

def sha512_hash(text):
    return hashlib.sha512(text.encode()).hexdigest()

def salted_hash(text, salt=None):
    if not salt:
        salt = os.urandom(16).hex()
    hashed = hashlib.sha256((salt + text).encode()).hexdigest()
    return {
        "salt": salt,
        "hash": hashed,
        "combined": f"{salt}:{hashed}"
    }