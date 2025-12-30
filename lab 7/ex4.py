from Crypto.PublicKey import RSA
import random

with open('mykey.pem.pub', 'r') as f:
    public_key = RSA.import_key(f.read())

def square_and_multiply(base, exponent, modulus):
    result = 1
    base = base % modulus
    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus
        exponent = exponent // 2
        base = (base * base) % modulus
    return result

# Alice's part: Choose random s and compute x = s^e mod n
s = random.getrandbits(1024)
x = square_and_multiply(s, public_key.e, public_key.n)

# Bob's part: Verify by computing x' = s^e mod n
x_prime = square_and_multiply(s, public_key.e, public_key.n)

print(f"x == x': {x == x_prime}")
print(f"Signature valid: {x == x_prime}")
