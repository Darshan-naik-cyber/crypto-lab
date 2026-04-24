from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import base64

key = b"0123456789abcdef"
iv = b"abcdef9876543210"

plaintext = b"FLAG{AES_MASTER}"

cipher = AES.new(key, AES.MODE_CBC, iv)
encrypted = cipher.encrypt(pad(plaintext, 16))

encoded = base64.b64encode(encrypted)

with open("vault.enc", "wb") as f:
    f.write(encoded)

print(encoded.decode())
