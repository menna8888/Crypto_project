import base64
import urllib.parse

def base64_encode(text):
    return base64.b64encode(text.encode()).decode()

def base64_decode(text):
    try:
        return base64.b64decode(text.encode()).decode()
    except Exception as e:
        return f"Error: {e}"

def hex_encode(text):
    return text.encode().hex()

def hex_decode(text):
    try:
        return bytes.fromhex(text).decode()
    except Exception as e:
        return f"Error: {e}"

def url_encode(text):
    return urllib.parse.quote(text)

def url_decode(text):
    try:
        return urllib.parse.unquote(text)
    except Exception as e:
        return f"Error: {e}"