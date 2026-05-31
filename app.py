from flask import Flask, render_template, request, session
from symmetric import *
from asymmetric import *
from encoding import *
from hashing import *

app = Flask(__name__)
app.secret_key = "secret123"


# ===== HOME =====
@app.route("/")
def home():
    return render_template("home.html")

# ===== SYMMETRIC =====
@app.route("/symmetric", methods=["GET", "POST"])
def symmetric():
    result = ""
    error = ""

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        key = request.form.get("key", "").strip()
        algo = request.form.get("algo")
        action = request.form.get("action")

        if not text:
            error = "⚠️ Please enter text first."
        elif not key:
            error = "⚠️ Please enter a secret key."
        elif not algo:
            error = "⚠️ Choose algorithm (AES / DES / 3DES)."
        elif action not in ["encrypt", "decrypt"]:
            error = "⚠️ Invalid action selected."

        else:
            try:
                if algo == "aes":
                    result = encrypt_aes(text, key) if action == "encrypt" else decrypt_aes(text, key)

                elif algo == "des":
                    if len(key) < 8:
                        error = "⚠️ DES key must be at least 8 characters."
                    else:
                        result = encrypt_des(text, key) if action == "encrypt" else decrypt_des(text, key)

                elif algo == "3des":
                    if len(key) < 16:
                        error = "⚠️ 3DES key should be long (16–24 chars)."
                    else:
                        try:
                            result = encrypt_3des(text, key) if action == "encrypt" else decrypt_3des(text, key)
                        except ValueError:
                            if action == "decrypt":
                                error = "❌ Wrong key or corrupted ciphertext."
                            else:
                                error = "⚠️ Weak 3DES key. Try a stronger key."

                else:
                    error = "⚠️ Unknown algorithm selected."

            except Exception:
                error = "❌ Operation failed."

    return render_template("symmetric.html", result=result, error=error)
# ===== RSA =====
@app.route("/rsa", methods=["GET", "POST"])
def rsa():
    result = ""
    error = ""
    public_key = None
    private_key = None
    action = ""   

    if request.method == "POST":
        action = request.form.get("action", "")
        text = request.form.get("text", "").strip()

        try:
            # Generate Keys
            if action == "generate":
                public_key, private_key = generate_keys()

                public_key = public_key.export_key().decode()
                private_key = private_key.export_key().decode()

            # Encrypt
            elif action == "encrypt":
                if not text:
                    error = "⚠️ Please enter message."
                else:
                    pub_str = request.form.get("public_key")

                    if not pub_str:
                        error = "⚠️ Please enter Public Key first."
                    else:
                        from Crypto.PublicKey import RSA
                        pub_key = RSA.import_key(pub_str)
                        result = rsa_encrypt(text, pub_key)

            # Decrypt
            elif action == "decrypt":
                if not text:
                    error = "⚠️ Please enter ciphertext."
                else:
                    priv_str = request.form.get("private_key")

                    if not priv_str:
                        error = "⚠️ Please enter Private Key first."
                    else:
                        from Crypto.PublicKey import RSA
                        priv_key = RSA.import_key(priv_str)
                        result = rsa_decrypt(text, priv_key)

        except Exception:
            error = "❌ RSA failed. Check your keys and input."

    return render_template(
        "rsa.html",
        result=result,
        error=error,
        public_key=public_key,
        private_key=private_key,
        action=action
    )


# ===== ENCODING =====
@app.route("/encoding", methods=["GET", "POST"])
def encoding():
    result = ""
    error = ""
    action = ""

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        action = request.form.get("action")

        if not text:
            error = "⚠️ Enter text first."
        else:
            try:
                if action == "base64_encode":
                    result = base64_encode(text)

                elif action == "base64_decode":
                    result = base64_decode(text)

                elif action == "hex_encode":
                    result = hex_encode(text)

                elif action == "hex_decode":
                    result = hex_decode(text)

                elif action == "url_encode":
                    result = url_encode(text)

                elif action == "url_decode":
                    result = url_decode(text)

                else:
                    error = "⚠️ Unknown encoding type."

            except Exception:
                error = "❌ Invalid input format."

    return render_template(
        "encoding.html",
        result=result,
        error=error,
        action=action
    )

# ===== HASHING =====
@app.route("/hashing", methods=["GET", "POST"])
def hashing():
    result = ""
    error = ""

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        action = request.form.get("action")

        if not text:
            error = "⚠️ Enter text to hash."
        else:
            try:
                if action == "sha256":
                    result = sha256_hash(text)
                elif action == "sha512":
                    result = sha512_hash(text)
                elif action == "salted":
                    data = salted_hash(text)
                    result = f"Salt: {data['salt']}\nHash: {data['hash']}\nCombined: {data['combined']}"
                else:
                    error = "⚠️ Unknown hashing type."
            except Exception:
                error = "❌ Hashing failed."

    return render_template("hashing.html", result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True)