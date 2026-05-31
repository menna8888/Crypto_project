from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

# Generate keys
def generate_keys():
    key = RSA.generate(2048)
    public_key = key.publickey()
    private_key = key
    return public_key, private_key

# Encrypt
def rsa_encrypt(message, public_key):
    cipher = PKCS1_OAEP.new(public_key)
    encrypted = cipher.encrypt(message.encode())
    return base64.b64encode(encrypted).decode()

# Decrypt
def rsa_decrypt(enc_message, private_key):
    cipher = PKCS1_OAEP.new(private_key)
    decoded = base64.b64decode(enc_message)
    return cipher.decrypt(decoded).decode()