from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256

def square_and_multiply(base, exponent, modulus):
    result = 1
    base = base % modulus
    exponent_bits = bin(exponent)[2:]  # Convert to binary string
    
    for bit in exponent_bits:
        result = (result * result) % modulus
        if bit == '1':
            result = (result * base) % modulus
    
    return result

# Load RSA keys
key = open('mykey.pem.pub','r').read()
public_key = RSA.importKey(key)

key = open('mykey.pem.priv','r').read()
private_key = RSA.importKey(key)

# Read message
with open('message.txt', 'rb') as f:
    message_bytes = f.read()

# Create signature: s ≡ x^d mod n
hash_obj = SHA256.new()
hash_obj.update(message_bytes)
hash_bytes = hash_obj.digest()
hash_value = int.from_bytes(hash_bytes, byteorder='big')

print("Original hash (hex):", hash_bytes.hex())

signature = square_and_multiply(hash_value, private_key.d, private_key.n)
print("Signature:", signature)

# Verify signature: x' ≡ s^e mod n
verified_hash_int = square_and_multiply(signature, public_key.e, public_key.n)
verified_hash_bytes = verified_hash_int.to_bytes((verified_hash_int.bit_length() + 7) // 8, byteorder='big')

print("Verified hash (hex):", verified_hash_bytes.hex())
print("Do the hash values match:", hash_bytes.hex() == verified_hash_bytes.hex())
