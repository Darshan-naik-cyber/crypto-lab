import hashlib

message = "Transfer 5000 to Bob"
signature = hashlib.sha256(message.encode()).hexdigest()
print("Verify if signature matches")
print(signature)
