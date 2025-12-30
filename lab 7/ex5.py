from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
import base64

def generate_RSA(bits=1024):
    key = RSA.generate(bits)
    private_key_pem = key.export_key().decode('utf-8')
    public_key_pem = key.publickey().export_key().decode('utf-8')
    return private_key_pem, public_key_pem

def encrypt_RSA(public_key_file, message):
    with open(public_key_file, 'r') as f:
        public_key = RSA.import_key(f.read())
    cipher = PKCS1_OAEP.new(public_key)
    if isinstance(message, str):
        message = message.encode('utf-8')
    ciphertext = cipher.encrypt(message)
    return base64.b64encode(ciphertext).decode('utf-8')

def decrypt_RSA(private_key_file, ciphertext):
    with open(private_key_file, 'r') as f:
        private_key = RSA.import_key(f.read())
    cipher = PKCS1_OAEP.new(private_key)
    ciphertext_bytes = base64.b64decode(ciphertext.encode('utf-8'))
    plaintext = cipher.decrypt(ciphertext_bytes)
    return plaintext.decode('utf-8')

def sign_data(private_key_file, data):
    with open(private_key_file, 'r') as f:
        private_key = RSA.import_key(f.read())
    if isinstance(data, str):
        data = data.encode('utf-8')
    hash_obj = SHA256.new(data)
    signer = pkcs1_15.new(private_key)
    signature = signer.sign(hash_obj)
    return base64.b64encode(signature).decode('utf-8')

def verify_sign(public_key_file, sign, data):
    try:
        with open(public_key_file, 'r') as f:
            public_key = RSA.import_key(f.read())
        if isinstance(data, str):
            data = data.encode('utf-8')
        hash_obj = SHA256.new(data)
        verifier = pkcs1_15.new(public_key)
        signature_bytes = base64.b64decode(sign.encode('utf-8'))
        verifier.verify(hash_obj, signature_bytes)
        return True
    except:
        return False

with open('mydata.txt', 'r') as f:
    data = f.read().strip()

encrypted = encrypt_RSA('mykey.pem.pub', data)
decrypted = decrypt_RSA('mykey.pem.priv', encrypted)
signature = sign_data('mykey.pem.priv', data)
is_valid = verify_sign('mykey.pem.pub', signature, data)

print(is_valid)

# new RSA (OAEP padded)
try:
    test_msg = "100"
    cipher1 = encrypt_RSA('mykey.pem.pub', test_msg)
    cipher2 = encrypt_RSA('mykey.pem.pub', test_msg)
    
    attack_works = cipher1 == cipher2  # Should be False
    print(f"Attack works: {not attack_works}") 
except:
    print("Attack works: False")
