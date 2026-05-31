from Crypto.Cipher import AES, DES, DES3
from Crypto.Util.Padding import pad, unpad
import base64

# Helper: fix key length
def fix_key(key, length):
    return key.ljust(length)[:length].encode()

# ================= AES =================

def encrypt_aes(text, key):
    key = fix_key(key, 16)
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(text.encode())
    return base64.b64encode(cipher.nonce + ciphertext).decode()

def decrypt_aes(enc_text, key):
    key = fix_key(key, 16)
    data = base64.b64decode(enc_text)
    nonce = data[:16]
    ciphertext = data[16:]
    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    return cipher.decrypt(ciphertext).decode()

# ================= DES =================

def encrypt_des(text, key):
    key = fix_key(key, 8)
    cipher = DES.new(key, DES.MODE_ECB)
    padded_text = pad(text.encode(), DES.block_size)
    ciphertext = cipher.encrypt(padded_text)
    return base64.b64encode(ciphertext).decode()

def decrypt_des(enc_text, key):
    key = fix_key(key, 8)
    cipher = DES.new(key, DES.MODE_ECB)
    data = base64.b64decode(enc_text)
    decrypted = unpad(cipher.decrypt(data), DES.block_size)
    return decrypted.decode()

# ================= 3DES =================

def encrypt_3des(text, key):
    key = fix_key(key, 24)

    # ensure valid 3DES key
    key = DES3.adjust_key_parity(key)

    cipher = DES3.new(key, DES3.MODE_ECB)
    padded_text = pad(text.encode(), DES3.block_size)
    ciphertext = cipher.encrypt(padded_text)
    return base64.b64encode(ciphertext).decode()

def decrypt_3des(enc_text, key):
    key = fix_key(key, 24)
    key = DES3.adjust_key_parity(key)

    cipher = DES3.new(key, DES3.MODE_ECB)
    data = base64.b64decode(enc_text)
    decrypted = unpad(cipher.decrypt(data), DES3.block_size)
    return decrypted.decode()