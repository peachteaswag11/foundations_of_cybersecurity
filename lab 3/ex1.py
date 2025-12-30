import hashlib

plaintext = "Pancakes"

result = hashlib.md5(plaintext.encode())

print("Plaintext:", plaintext)
print("MD5 hash:", result.hexdigest())
