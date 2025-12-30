from Crypto.PublicKey import RSA
import base64

def square_and_multiply(base, exponent, modulus):
    result = 1
    base = base % modulus
    exponent_bits = bin(exponent)[2:]
    for bit in exponent_bits:
        result = (result * result) % modulus
        if bit == '1':
            result = (result * base) % modulus
    return result

# Load keys
with open('mykey.pem.pub', 'r') as f:
    public_key = RSA.import_key(f.read())
with open('mykey.pem.priv', 'r') as f:
    private_key = RSA.import_key(f.read())

# 1. Encrypt integer 100 using public key
y = 100
encrypted_y = square_and_multiply(y, public_key.e, public_key.n)

# 2. Choose multiplier s=2 and calculate s^e mod n
s = 2
s_encrypted = square_and_multiply(s, public_key.e, public_key.n)

# 3. Multiply the two numbers: m = y * s^e mod n
m = (encrypted_y * s_encrypted) % public_key.n

# 4. Decrypt using private key
decrypted_result = square_and_multiply(m, private_key.d, private_key.n)

# Output
encrypted_bytes = encrypted_y.to_bytes((encrypted_y.bit_length() + 7) // 8, 'big')
modified_bytes = m.to_bytes((m.bit_length() + 7) // 8, 'big')

print("Encrypting: 100")
print("Result:")
print(base64.b64encode(encrypted_bytes).decode('utf-8'))
print("Modified to:")
print(base64.b64encode(modified_bytes).decode('utf-8'))
print(f"Decrypted: {decrypted_result}")
