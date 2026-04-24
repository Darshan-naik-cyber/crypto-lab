import hashlib
message = "Transfer 5000 to Bob"
print(hashlib.sha256(message.encode()).hexdigest())
