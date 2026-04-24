import os
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

key = b"0123456789abcdef"
iv = b"abcdef9876543210"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "vault.enc")

with open(file_path, "rb") as f:
    raw_data = f.read()

ciphertext = base64.b64decode(raw_data.strip())

cipher = AES.new(key, AES.MODE_CBC, iv)
plaintext = unpad(cipher.decrypt(ciphertext), 16)

print("Recovered Flag:", plaintext.decode())
