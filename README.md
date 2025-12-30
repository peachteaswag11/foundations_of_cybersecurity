# Foundations of Cybersecurity - Lab Projects

> My comprehensive collection of cryptography implementations and security analyses from my Foundations of Cybersecurity course

## 📚 Overview

This repository documents a complete journey through modern cryptography, from classical ciphers to contemporary public-key systems. Each lab builds upon previous concepts, providing hands-on experience with both cryptographic implementation and cryptanalysis.

**Course:** Foundations of Cybersecurity  
**Year:** 2025

## 📁 Repository Structure

```
foundations_of_cybersecurity/
├── lab 1/ ─── Classical Ciphers & File Operations
├── lab 2/ ─── Substitution Ciphers & One-Time Pad Security
├── lab 3/ ─── Hash Functions & Password Security
├── lab 4/ ─── Block Ciphers & Mode of Operation
├── lab 5/ ─── Finite Field Arithmetic for Cryptography
├── lab 6/ ─── Public-Key Cryptography & Key Exchange
└── lab 7/ ─── RSA Implementation & Digital Signatures
```

## 🎯 Learning Path

The labs follow a structured progression:
1. **Classical Cryptography** → Understanding basic encryption principles
2. **Statistical Analysis** → Breaking weak ciphers through frequency analysis
3. **Hash Functions** → One-way functions and password security
4. **Symmetric Encryption** → Modern block ciphers and their weaknesses
5. **Mathematical Foundations** → Algebra required for modern crypto
6. **Key Exchange** → Solving the key distribution problem
7. **Public-Key Systems** → Asymmetric cryptography and digital signatures

---

## Lab 1: Classical Ciphers 🔤

**Objective:** Understand fundamental encryption concepts through implementation of classical ciphers

### Background
Classical ciphers form the foundation of cryptographic thinking. While computationally weak by modern standards, they introduce core concepts like keyspace, encryption/decryption symmetry, and the importance of key secrecy.

### Implementations

#### 1. Shift Cipher (ex1.py)
**Algorithm:** Caesar Cipher variant for full ASCII printable set

```python
cipher_char = (plaintext_char + key) mod 100  # encryption
plaintext_char = (cipher_char - key) mod 100  # decryption
```

**Features:**
- Operates on all 100 printable ASCII characters (not just A-Z)
- Bidirectional: same code handles encryption (`-m e`) and decryption (`-m d`)
- Command-line interface with file I/O
- Input validation for key range and mode parameters

**Usage Example:**
```bash
python ex1.py -i plaintext.txt -o encrypted.txt -k 42 -m e
python ex1.py -i encrypted.txt -o decrypted.txt -k 42 -m d
```

#### 2. Binary Shift Cipher (ex2.py)
**Algorithm:** Byte-wise shift cipher for arbitrary file types

```python
encrypted_byte = (original_byte + key) mod 256
```

**Advanced Features:**
- **File Type Detection:** Identifies PNG, PDF, GIF, JPG, ZIP via magic bytes
- **Binary Data Handling:** Preserves file structure and metadata
- **Byte-level Operations:** Works with any file format
- **Format Preservation:** Encrypted files maintain original size

**Key Insight:** Demonstrates that encryption can be applied at the byte level, enabling protection of any digital content, not just text.

### Key Concepts Learned

| Concept | Description |
|---------|-------------|
| **Symmetric Encryption** | Same key for encryption and decryption |
| **Keyspace** | 100 possible keys (easily brute-forced) |
| **Cipher Weakness** | Shift ciphers vulnerable to frequency analysis |
| **File I/O** | Reading/writing both text and binary data |
| **Magic Bytes** | File format identification without extensions |

### ⚠️ Security Analysis
- **Vulnerability:** Only 100 possible keys → trivial brute-force attack
- **Pattern Preservation:** Same plaintext character always maps to same ciphertext
- **Modern Equivalent:** ROT13 (still used for obscuring, not securing)

---

## Lab 2: Substitution Ciphers & One-Time Pad 🔐

**Objective:** Master cryptanalysis techniques and understand both breakable and theoretically unbreakable ciphers

### Background
This lab explores the spectrum from weak substitution ciphers to the theoretically perfect One-Time Pad, demonstrating how mathematical properties determine cipher strength.

### Implementations

#### 1. Frequency Analysis Attack (ex1.py)
**Target:** Monoalphabetic substitution cipher

**Attack Methodology:**
1. **Statistical Collection:** Count character frequencies in ciphertext
2. **Pattern Matching:** Compare against known English letter frequencies
3. **Iterative Decryption:** Map most frequent cipher chars to most frequent English letters
4. **Refinement:** Adjust mapping based on common words and bigrams

**Results:**
- Successfully decrypted `story_cipher.txt` without knowing the key
- Created complete substitution map (26 character mappings)
- Demonstrated that statistical patterns leak information

**English Frequency Reference:**
```
Most common: E, T, A, O, I, N, S, H, R
Least common: Z, Q, X, J, K
```

#### 2. One-Time Pad Manipulation (ex2.py)
**Concept:** Demonstrating OTP malleability despite perfect secrecy

**Encryption Scheme:**
```python
C = P ⊕ K  # encryption (XOR)
P = C ⊕ K  # decryption (XOR)
```

**Attack Vector:**
Even without knowing the key, we can manipulate the ciphertext to change specific plaintext bits:

```python
C' = C ⊕ (P₁ ⊕ P₂)
# Decrypting C' produces P₂ instead of P₁
```

**Practical Demonstration:**
- **Original Message:** "Student ID 1000000 gets 0 points"
- **Modified Message:** "Student ID 1007937 gets 4 points"
- **Attack Method:** XOR ciphertext with difference between original and desired plaintext
- **Key Point:** Modified ciphertext decrypts to our chosen message

### Key Concepts Learned

| Concept | Description |
|---------|-------------|
| **Frequency Analysis** | Statistical attack on substitution ciphers |
| **Perfect Secrecy** | OTP provides information-theoretic security |
| **Malleability** | Ability to modify ciphertext to alter plaintext |
| **XOR Properties** | P ⊕ P = 0, P ⊕ 0 = P, XOR is commutative |
| **Trade-offs** | Perfect secrecy vs. message integrity |

### Security Analysis

**Substitution Cipher:**
- ❌ Vulnerable to frequency analysis
- ❌ Pattern preservation exposes statistical structure
- ✅ 26! ≈ 10²⁶ possible keys (large keyspace doesn't guarantee security)

**One-Time Pad:**
- ✅ Perfectly secure IF used correctly (key ≥ message length, truly random, never reused)
- ❌ Malleable: no integrity protection
- ❌ Key distribution problem
- ❌ Key must be as long as all messages combined

---

## Lab 3: Hash Functions & Password Security 🔒

**Objective:** Understand cryptographic hash functions and password storage security through practical attacks

### Background
Cryptographic hash functions are fundamental to modern security, used in password storage, digital signatures, and data integrity verification. This lab explores both their proper use and vulnerabilities when misused.

### Implementations

#### 1. MD5 Hash Generation (ex1.py)
**Concept:** One-way hash function basics

**Hash Properties:**
```python
H("Pancakes") = "c28f2d4057c8b80e2554c4116c6e0f0e"  # 128-bit output
```

**Key Properties:**
- **Deterministic:** Same input always produces same output
- **One-way:** Cannot reverse hash to find input
- **Fixed Size:** Any input → 128-bit output
- **Avalanche Effect:** Small input change → completely different hash

#### 2. Brute-Force Hash Cracking (ex2.py)
**Target:** Crack MD5 hashes of 5-character passwords

**Attack Parameters:**
- **Charset:** `a-z` (26) + `0-9` (10) = 36 characters
- **Keyspace:** 36⁵ = 60,466,176 possible passwords
- **Method:** Exhaustive search through all combinations

**Algorithm:**
```python
for password in all_combinations(charset, length=5):
    if md5(password) in target_hashes:
        cracked[md5(password)] = password
```

**Performance Results:**
- Successfully cracked all hashes in `hash5.txt`
- Average time: ~0.XX seconds per hash (varies by hardware)
- Demonstrates feasibility of brute-force on short passwords

**Key Insight:** Short passwords with limited character sets are vulnerable even with one-way hash functions.

#### 3. Salted Hash Analysis (ex3.py)
**Concept:** Salt as a defense mechanism against precomputed attacks

**Salting Process:**
```python
salt = random_char()  # e.g., 'x'
salted_password = password + salt  # e.g., "admin" + "x" = "adminx"
hash = md5(salted_password)
store: (hash, salt)  # both stored in database
```

**Attack Complexity:**
- **Unsalted:** 36⁵ = 60.4M hashes to crack N passwords
- **Salted:** 36⁵ × 26 = 1.57B hashes to crack N passwords
- **Rainbow Table Defense:** Each salt requires separate precomputed table

**Implementation:**
1. Generated salted hashes for cracked passwords
2. Performed brute-force attack accounting for salt values
3. Compared computational cost: salted vs. unsalted

**Timing Analysis:**
| Operation | Time | Hashes Computed |
|-----------|------|-----------------|
| Generate salted hashes | ~0.0X seconds | 100 |
| Crack salted hashes | ~XX seconds | Up to 1.57B |
| **Slowdown Factor** | **~26×** | **Per password** |

### 🎓 Key Concepts Learned

| Concept | Description |
|---------|-------------|
| **One-Way Function** | Easy to compute forward, hard to reverse |
| **Collision Resistance** | Hard to find two inputs with same hash |
| **Preimage Resistance** | Given hash, hard to find original input |
| **Rainbow Tables** | Precomputed hash tables for fast cracking |
| **Salt** | Random data added to prevent precomputation |
| **Keyspace Analysis** | Calculating computational cost of attacks |

### Security Analysis

**Why MD5 is Broken (but still useful for learning):**
- ❌ Collision attacks found (can create two files with same hash)
- ❌ Fast computation enables rapid brute-forcing
- ❌ Not recommended for passwords (use bcrypt, Argon2, or PBKDF2)
- ✅ Still useful for checksums and non-security applications

**Defense Mechanisms:**
1. **Salting:** Prevents rainbow table attacks
2. **Key Stretching:** Iterate hash function thousands of times (PBKDF2)
3. **Memory-Hard Functions:** Require significant RAM (Argon2)
4. **Length Requirements:** Increase keyspace exponentially
5. **Rate Limiting:** Slow down online brute-force attempts

### Real-World Implications
- **Password Policy:** Minimum 12+ characters with mixed character types
- **Database Breach:** Salted hashes protect users even when database is stolen
- **Computational Cost:** Modern password hashes intentionally slow (100ms+ per attempt)

---

## Lab 4: Block Ciphers & PRESENT Algorithm 🔐

**Objective:** Implement a modern block cipher and understand the critical importance of encryption modes

### Background
Block ciphers are the workhorses of modern symmetric cryptography. PRESENT is a lightweight cipher designed for resource-constrained devices (RFID tags, smart cards), teaching fundamental concepts applicable to AES and other ciphers.

### Implementations

#### 1. PRESENT Block Cipher (present.py)
**Specification:** ISO/IEC 29192-2:2012 lightweight cipher

**Architecture: Substitution-Permutation Network (SPN)**

```
┌─────────────────────────────────────┐
│ Plaintext (64 bits)                 │
└───────────┬─────────────────────────┘
            │
            ├─► Round 1-31:
            │   ├─► addRoundKey (XOR with round key)
            │   ├─► sBoxLayer (4-bit substitution × 16)
            │   └─► pLayer (bit permutation)
            │
            ├─► Round 32: addRoundKey (final)
            │
            ▼
┌─────────────────────────────────────┐
│ Ciphertext (64 bits)                │
└─────────────────────────────────────┘
```

**Components:**

1. **S-Box (Substitution Layer):**
   - 4-bit nonlinear substitution
   - Provides confusion (non-linearity)
   - Applied to each 4-bit nibble (16 times per round)
   ```python
   sbox = [0xC, 0x5, 0x6, 0xB, 0x9, 0x0, 0xA, 0xD,
           0x3, 0xE, 0xF, 0x8, 0x4, 0x7, 0x1, 0x2]
   ```

2. **P-Box (Permutation Layer):**
   - Bit-level permutation across entire 64-bit block
   - Provides diffusion (spreads influence of each bit)
   - Ensures bits from different S-boxes mix

3. **Key Schedule:**
   - Generates 32 round keys from 80-bit master key
   - Each round: rotate, substitute, XOR with round counter
   ```python
   key = rotate_left(key, 61, 80)
   key = sbox(key[76:80]) || key[0:76]
   key = key ⊕ round_counter
   ```

**Inverse Operations:**
- Implemented `present_inv()` with inverse S-box and P-box
- Decryption uses round keys in reverse order

#### 2. ECB Mode Implementation (ecb.py)
**Electronic Codebook Mode:** Simplest block cipher mode

**Operation:**
```python
# Encryption
for each 64-bit block:
    ciphertext_block = PRESENT(plaintext_block, key)

# Decryption  
for each 64-bit block:
    plaintext_block = PRESENT_inv(ciphertext_block, key)
```

**Features:**
- Reads files in 8-byte (64-bit) chunks
- Applies zero-padding to incomplete final blocks
- Processes arbitrary file sizes
- Hex key input from external file

**Command-Line Interface:**
```bash
# Encryption
python ecb.py -i Tux.pbm -o Tux_enc.pbm -k key.txt -m enc

# Decryption
python ecb.py -i Tux_enc.pbm -o Tux_dec.pbm -k key.txt -m dec
```

#### 3. Visual Security Analysis
**Experiment:** Encrypted Tux penguin image (PBM format)

**Observation:** Encrypted image reveals original penguin shape!

**Why ECB Fails:**
```
Plaintext:   [Block₁] [Block₁] [Block₂] [Block₁] ...  # Repeated blocks
Ciphertext:  [Enc₁]   [Enc₁]   [Enc₂]   [Enc₁]   ...  # Same patterns!
```

- Identical plaintext blocks → identical ciphertext blocks
- Image patterns preserved through encryption
- Statistical structure leaks information

### Key Concepts Learned

| Concept | Description |
|---------|-------------|
| **Confusion** | S-box makes relationship between key and ciphertext complex |
| **Diffusion** | P-box spreads plaintext influence across ciphertext |
| **Feistel vs SPN** | PRESENT uses SPN (like AES), not Feistel (like DES) |
| **Lightweight Crypto** | Optimized for hardware with minimal gates |
| **Mode of Operation** | Block cipher alone ≠ secure encryption |
| **ECB Weakness** | Pattern preservation in structured data |

### Security Analysis

**PRESENT Cipher Security:**
- ✅ 31 rounds provide sufficient confusion and diffusion
- ✅ No practical attacks on full-round PRESENT
- ✅ Suitable for low-power devices
- ⚠️ 80-bit key considered marginal by modern standards (128-bit preferred)

**ECB Mode Security:**
- ❌ **Never use ECB for real applications**
- ❌ Identical blocks reveal patterns
- ❌ No IV (initialization vector)
- ❌ Vulnerable to known-plaintext attacks
- ✅ Only acceptable for single-block messages or random data

**Proper Modes of Operation:**
- **CBC** (Cipher Block Chaining): Each block XORed with previous ciphertext
- **CTR** (Counter Mode): Turns block cipher into stream cipher
- **GCM** (Galois/Counter Mode): Provides both encryption and authentication

### Real-World Applications
- **PRESENT Usage:** RFID tags, IoT sensors, smart cards
- **AES Alternative:** When hardware resources extremely limited
- **Teaching Tool:** Demonstrates SPN structure used in AES

---

## Lab 5: Finite Field Arithmetic 🧮

**Objective:** Master the mathematical foundations of modern cryptography through Galois Field arithmetic

### Background
Finite fields (Galois Fields) are the mathematical backbone of AES, error-correcting codes, and many cryptographic protocols. Understanding GF(2ⁿ) arithmetic is essential for comprehending how modern ciphers achieve their security properties.

### Implementation: Polynomial2 Class

#### Core Structure
**Representation:** Polynomials over GF(2) with binary coefficients

Example: `x³ + x + 1` → `[1, 1, 0, 1]` (coefficients: x⁰, x¹, x², x³)

```python
p1 = Polynomial2([1, 1, 0, 1])  # x³ + x + 1
p2 = Polynomial2([1, 0, 1])     # x² + 1
```

#### 1. Addition and Subtraction
**Rule in GF(2):** Addition = Subtraction = XOR

```python
p1.add(p2)  # (x³ + x + 1) + (x² + 1) = x³ + x² + x
```

**Why XOR?**
- In GF(2): 0 + 0 = 0, 0 + 1 = 1, 1 + 1 = 0
- Same as XOR operation
- Addition and subtraction are identical
- No carries or borrows

**Mathematical Property:**
```
  1011  (x³ + x + 1)
⊕ 0101  (x² + 1)
------
  1110  (x³ + x² + x)
```

#### 2. Multiplication
**Process:** Polynomial multiplication followed by modular reduction

**Step 1: Standard Polynomial Multiplication**
```python
(x² + 1) × (x + 1) = x³ + x² + x + 1
```

**Step 2: Modular Reduction (if modulus provided)**
```python
result = p1.mul(p2, modp)
# Reduces result modulo irreducible polynomial
```

**Example with AES Field GF(2⁸):**
```python
modulus = Polynomial2([1,1,0,1,1,0,0,0,1])  # x⁸ + x⁴ + x³ + x + 1
result = p1.mul(p2, modulus)  # Result guaranteed < 256
```

**Implementation:**
- Uses shift-and-add algorithm
- ANDs coefficients, XORs products
- Efficiently handles arbitrary-length polynomials

#### 3. Division
**Long Division over GF(2)**

```python
quotient, remainder = dividend.div(divisor)
```

**Algorithm:**
1. Align divisor with highest degree term of dividend
2. XOR divisor from dividend
3. Shift right and repeat
4. Continue until dividend degree < divisor degree

**Use Cases:**
- Computing modular reductions
- Finding remainders for finite field operations
- GCD calculations (extended Euclidean algorithm)

### Key Concepts Learned

| Concept | Description |
|---------|-------------|
| **GF(2)** | Field with two elements {0, 1} |
| **GF(2ⁿ)** | Extension field with 2ⁿ elements |
| **Irreducible Polynomial** | Cannot factor over GF(2); defines field structure |
| **Modular Reduction** | Keeps results within field |
| **Field Properties** | Closure, associativity, commutativity, distributivity |

### Cryptographic Applications

#### AES (Advanced Encryption Standard)
**Field:** GF(2⁸) with modulus m(x) = x⁸ + x⁴ + x³ + x + 1

```python
# AES MixColumns uses GF(2⁸) multiplication
result = byte.mul(Polynomial2([0,1,0]), aes_modulus)  # Multiply by 0x02
```

**Operations in AES:**
- **MixColumns:** Matrix multiplication in GF(2⁸)
- **SubBytes:** Multiplicative inverse in GF(2⁸)
- All byte operations happen in this field

#### Error-Correcting Codes
- **Reed-Solomon:** Uses GF(2⁸) for CD/DVD error correction
- **BCH Codes:** Generalization using various GF(2ⁿ)

#### Why GF(2ⁿ)?  
✅ **Efficient:** XOR implemented in single CPU cycle  
✅ **No Overflow:** All operations stay within n bits  
✅ **Uniform:** Every non-zero element has multiplicative inverse  
✅ **Hardware-Friendly:** Easy to implement in circuits

### Mathematical Insights

**Irreducible Polynomial Importance:**
```python
# Without modulus: unbounded growth
p = x × x × x × ...  # Degree keeps increasing

# With irreducible modulus: stays in GF(2⁸)
p = (x⁷ + x⁶ + ...) mod m(x)  # Always < x⁸
```

**Field vs. Ring:**
- **Ring:** Only + and × (e.g., integers)
- **Field:** Also has division (every non-zero element invertible)
- GF(2ⁿ) with irreducible modulus = Field ✓

### Testing Example
```python
# Define polynomials
p1 = Polynomial2([1, 0, 1, 1])      # x³ + x + 1
p2 = Polynomial2([1, 1])             # x + 1
modulus = Polynomial2([1,1,0,1,1])  # x⁴ + x³+ x + 1

# Operations
sum_result = p1.add(p2)              # x³ + 1
prod = p1.mul(p2, modulus)           # Multiply mod irreducible poly
quot, rem = p1.div(p2)               # Division with remainder
```

---

## Lab 6: Diffie-Hellman Key Exchange 🔑

**Objective:** Solve the key distribution problem using public-key cryptography

### Background
The Diffie-Hellman Key Exchange (DHKE), published in 1976, revolutionized cryptography by enabling two parties to establish a shared secret over an insecure channel without prior communication. Its security relies on the computational difficulty of the discrete logarithm problem.

### The Key Distribution Problem

**Traditional Challenge:**
- Alice and Bob want to communicate securely
- They need a shared secret key
- But they've never met and communicate over public internet
- Any key sent directly can be intercepted

**DHKE Solution:** Create shared secret without ever transmitting it!

### Implementations

#### 1. Prime Number Generation (primes_template.py)

##### A. Square-and-Multiply Algorithm
**Purpose:** Efficient modular exponentiation (critical for crypto)

**Problem:** Calculate aˣ mod n for large x

**Naive Approach:**
```python
# TOO SLOW for crypto-sized numbers!
result = (a ** x) % n  # Intermediate values can be enormous
```

**Optimized Approach:**
```python
def square_multiply(a, x, n):
    result = 1
    base = a % n
    while x > 0:
        if x % 2 == 1:           # If bit is 1
            result = (result * base) % n
        base = (base * base) % n  # Square base
        x = x // 2               # Shift to next bit
    return result
```

**Complexity:** O(log x) instead of O(x)

**Example:**
```
Calculate 5¹³ mod 7:
13 = 1101₂ (binary)

5¹ mod 7 = 5
5² mod 7 = 4
5⁴ mod 7 = 2  
5⁸ mod 7 = 4

5¹³ = 5⁸ × 5⁴ × 5¹ = 4 × 2 × 5 mod 7 = 5
```

##### B. Miller-Rabin Primality Test
**Purpose:** Probabilistic primality testing

**Mathematical Foundation:**
For prime p and any a: aᵖ⁻¹ ≡ 1 (mod p) [Fermat's Little Theorem]

**Enhanced Test:**
1. Write n - 1 = 2ʳ × d (factor out powers of 2)
2. Compute x = aᵈ mod n
3. If x = 1 or x = n - 1: probably prime
4. Square x repeatedly (r - 1 times)
5. If any x = n - 1: probably prime
6. Otherwise: definitely composite

**Implementation:**
```python
def miller_rabin(n, a):
    # Write n-1 as 2^r × d
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    
    x = square_multiply(a, d, n)
    if x == 1 or x == n - 1:
        return True  # Probably prime
    
    for _ in range(r - 1):
        x = (x * x) % n
        if x == n - 1:
            return True
    
    return False  # Definitely composite
```

**Witness Selection:**
```python
bases = [2, 3, 5, 7, 11]  # Multiple witnesses reduce error
```

**Accuracy:**
- Each witness: ≤ 25% false positive probability
- 5 witnesses: ≤ (0.25)⁵ ≈ 0.0977% error rate
- Industry standard: 40+ rounds for cryptographic primes

##### C. Prime Generation
```python
def gen_prime_nbits(n):
    while True:
        candidate = random.getrandbits(n)  # Random n-bit number
        if candidate % 2 == 0:
            candidate += 1  # Make odd
        
        # Test with multiple witnesses
        if all(miller_rabin(candidate, a) for a in [2,3,5,7,11]):
            return candidate
```

#### 2. Diffie-Hellman Key Exchange (dhke_template.py)

##### Protocol Flow

```
Public Parameters (shared openly):
  p = large prime (e.g., 80-bit)
  α = generator (usually 2, 3, or 5)

Alice's Side:              Bob's Side:
──────────────              ──────────────
a = random(2, p-2)        b = random(2, p-2)
  ↓                         ↓
A = α^a mod p             B = α^b mod p
  ↓                         ↓
  └───→ Send A ────→────→───┤
                            │
  ┌───← Send B ←────←───←───┘
  ↓                         ↓
K = B^a mod p             K = A^b mod p
  ↓                         ↓
BOTH HAVE SAME KEY K!
```

##### Mathematical Magic
**Why it works:**
```
Alice computes: K = B^a mod p = (α^b)^a mod p = α^(ab) mod p
Bob computes:   K = A^b mod p = (α^a)^b mod p = α^(ab) mod p

Same result: K = α^(ab) mod p
```

**Why it's secure:**
- Attacker sees: p, α, A = α^a mod p, B = α^b mod p
- Attacker needs: K = α^(ab) mod p
- **Discrete Log Problem:** Given α^a, finding a is computationally infeasible
- No known efficient algorithm for large primes (1024+ bits)

##### Implementation Details

**Setup:**
```python
def dhke_setup(nb):
    p = gen_prime_nbits(nb)  # Generate large prime
    alpha = random.choice([2, 3, 5])  # Small generator
    return p, alpha
```

**Key Generation:**
```python
# Private key: random number
def gen_priv_key(p):
    return random.randint(2, p - 2)

# Public key: exponentiation
def get_pub_key(alpha, a, p):
    return square_multiply(alpha, a, p)

# Shared secret: exponentiation with other's public key
def get_shared_key(keypub, keypriv, p):
    return square_multiply(keypub, keypriv, p)
```

**Example Execution:**
```python
p, alpha = dhke_setup(80)      # 80-bit prime
print(f"p = {p}")              # Public
print(f"alpha = {alpha}")      # Public

a = gen_priv_key(p)            # Alice's secret
b = gen_priv_key(p)            # Bob's secret

A = get_pub_key(alpha, a, p)   # Alice's public
B = get_pub_key(alpha, b, p)   # Bob's public

K_alice = get_shared_key(B, a, p)  # Alice computes
K_bob = get_shared_key(A, b, p)    # Bob computes

assert K_alice == K_bob  # Keys match!
```

### Key Concepts Learned

| Concept | Description |
|---------|-------------|
| **Discrete Log Problem** | Given g^x mod p, finding x is hard |
| **Generator** | Element that generates all elements via exponentiation |
| **Modular Exponentiation** | Fast computation of a^x mod n |
| **Probabilistic Algorithms** | Acceptable tiny error probability for efficiency |
| **Public-Key Crypto** | Different keys for encryption and decryption |
| **Perfect Forward Secrecy** | Session keys not compromised if long-term key leaked |

### Security Analysis

**Strengths:**
- ✅ No prior shared secret needed
- ✅ Secure against passive eavesdropping
- ✅ Ephemeral keys provide forward secrecy
- ✅ Foundation for TLS/SSL, IPsec, SSH

**Vulnerabilities:**
- ❌ **Man-in-the-Middle (MITM):** No authentication
  - Attacker intercepts and substitutes their own keys
  - Solved by: digital signatures, certificates (PKI)
- ❌ **Small Subgroup Attack:** If generator chosen poorly
- ❌ **Quantum Computers:** Shor's algorithm breaks discrete log

**Modern Parameters:**
- 2048-bit minimum for security through 2030
- 3072-bit recommended for long-term security
- Elliptic Curve DH (ECDH) provides same security with smaller keys

### Real-World Applications

**TLS/SSL Handshake:**
1. Client and server agree on cipher suite
2. Perform DHKE to establish session key
3. Use symmetric encryption (AES) for actual data
4. Certificates provide authentication (prevent MITM)

**Perfect Forward Secrecy:**
- Generate fresh DH keys for each session
- Compromise of long-term key doesn't decrypt past sessions
- Critical for privacy in modern communications

---

## Lab 7: RSA Cryptosystem & Digital Signatures 🔐

**Objective:** Master the most widely-used public-key cryptosystem and understand digital signatures

### Background
RSA (Rivest-Shamir-Adleman, 1977) revolutionized secure communications by introducing practical public-key cryptography. It provides both encryption and digital signatures, forming the backbone of internet security (HTTPS, email encryption, code signing).

### RSA Mathematical Foundation

**Key Generation:**
```
1. Choose two large primes: p, q
2. Compute modulus: n = p × q
3. Compute totient: φ(n) = (p-1)(q-1)
4. Choose public exponent: e (commonly 65537)
5. Compute private exponent: d ≡ e⁻¹ mod φ(n)

Public Key:  (n, e)
Private Key: (n, d)
```

**Core Operations:**
```
Encryption:  C ≡ M^e mod n
Decryption:  M ≡ C^d mod n
Signature:   s ≡ H(M)^d mod n
Verify:      H(M) ≡ s^e mod n
```

### Implementations

#### 1. RSA Digital Signatures (ex2.py)
**Purpose:** Prove message authenticity and integrity

##### Hash-Then-Sign Paradigm
**Problem:** RSA can only sign messages smaller than modulus n  
**Solution:** Hash message first (always fixed size)

```python
# Load keys
public_key = RSA.import_key(open('mykey.pem.pub').read())
private_key = RSA.import_key(open('mykey.pem.priv').read())

# Read and hash message
message = open('message.txt', 'rb').read()
hash_obj = SHA256.new(message)  # 256-bit hash
hash_value = int.from_bytes(hash_obj.digest(), 'big')

# Sign: s ≡ H(m)^d mod n
signature = square_and_multiply(hash_value, private_key.d, private_key.n)

# Verify: H'(m) ≡ s^e mod n
verified_hash = square_and_multiply(signature, public_key.e, public_key.n)

assert hash_value == verified_hash  # Signature valid!
```

**Why SHA-256?**
- Fixed 256-bit output regardless of message size
- Collision-resistant (can't find two messages with same hash)
- One-way (can't reverse hash to find message)

**Security Properties:**
✅ **Authentication:** Only private key holder can create valid signature  
✅ **Integrity:** Any message modification invalidates signature  
✅ **Non-repudiation:** Signer cannot deny signing

#### 2. RSA Homomorphic Property (ex3.py)
**Concept:** Demonstrate RSA malleability (security vulnerability)

##### The Multiplicative Property
**Mathematical Fact:**
```
Enc(m₁) × Enc(m₂) ≡ (m₁^e) × (m₂^e) ≡ (m₁ × m₂)^e ≡ Enc(m₁ × m₂) mod n
```

**Practical Attack:**
```python
# Encrypt integer 100
y = 100
encrypted_y = square_and_multiply(y, public_key.e, public_key.n)

# Choose multiplier s=2
s = 2
s_encrypted = square_and_multiply(s, public_key.e, public_key.n)

# Multiply ciphertexts: m = Enc(100) × Enc(2)
m = (encrypted_y * s_encrypted) % public_key.n

# Decrypt modified ciphertext
decrypted = square_and_multiply(m, private_key.d, private_key.n)
print(f"Decrypted: {decrypted}")  # Output: 200!
```

**Attack Implications:**
- Manipulated ciphertext without knowing plaintext
- Changed encrypted value from 100 to 200
- Demonstrates **textbook RSA is malleable**

**Real-World Prevention:**
- Use OAEP padding (randomizes encryption)
- Add message authentication codes (MAC)
- Never use raw RSA encryption

#### 3. Blind Signatures (ex4.py)
**Concept:** Get signature without revealing message content

##### Protocol Flow
```
Alice (wants signature)        Bob (signs blindly)
───────────────────           ─────────────────
1. Choose random r
2. Blind: x = m × r^e mod n
          └──→ Send x ───→─────┐
                              3. Sign: s' = x^d mod n
          ┌──← Send s' ←───────┘
4. Unblind: s = s' × r⁻¹ mod n
5. Verify: s^e ≡ m mod n ✓
```

**Implementation:**
```python
# Alice's blinding
s = random.getrandbits(1024)  # Random blinding factor
x = square_and_multiply(s, public_key.e, public_key.n)  # r^e mod n

# Bob signs (without knowing what he's signing!)
x_prime = square_and_multiply(x, public_key.e, public_key.n)

# Verification
verified = x == x_prime
```

**Applications:**
- **Digital Cash:** Bank signs coins without knowing serial numbers
- **Anonymous Voting:** Votes certified without revealing voter
- **Privacy-Preserving Protocols:** Authentication without identification

#### 4. Production-Ready RSA (ex5.py)
**Purpose:** Complete, secure RSA implementation using industry standards

##### Key Generation
```python
def generate_RSA(bits=1024):
    key = RSA.generate(bits)
    private_key = key.export_key().decode('utf-8')
    public_key = key.publickey().export_key().decode('utf-8')
    return private_key, public_key
```

##### PKCS#1 OAEP Encryption
**OAEP = Optimal Asymmetric Encryption Padding**

```python
def encrypt_RSA(public_key_file, message):
    public_key = RSA.import_key(open(public_key_file).read())
    cipher = PKCS1_OAEP.new(public_key)  # OAEP padding
    ciphertext = cipher.encrypt(message.encode('utf-8'))
    return base64.b64encode(ciphertext).decode('utf-8')
```

**OAEP Benefits:**
- Randomized padding prevents identical plaintexts → identical ciphertexts
- Defeats chosen-ciphertext attacks (CCA)
- Provides semantic security
- Industry standard (TLS, PGP, S/MIME)

##### PKCS#1 v1.5 Signatures
```python
def sign_data(private_key_file, data):
    private_key = RSA.import_key(open(private_key_file).read())
    hash_obj = SHA256.new(data.encode('utf-8'))
    signer = pkcs1_15.new(private_key)
    signature = signer.sign(hash_obj)
    return base64.b64encode(signature).decode('utf-8')

def verify_sign(public_key_file, signature, data):
    public_key = RSA.import_key(open(public_key_file).read())
    hash_obj = SHA256.new(data.encode('utf-8'))
    verifier = pkcs1_15.new(public_key)
    sig_bytes = base64.b64decode(signature)
    try:
        verifier.verify(hash_obj, sig_bytes)
        return True
    except ValueError:
        return False
```

**Complete API:**
```python
# Generate keys
private, public = generate_RSA(2048)

# Encrypt
cipher = encrypt_RSA('public.pem', 'Secret message')

# Decrypt
plain = decrypt_RSA('private.pem', cipher)

# Sign
sig = sign_data('private.pem', 'Document to sign')

# Verify
valid = verify_sign('public.pem', sig, 'Document to sign')
```

### Key Concepts Learned

| Concept | Description |
|---------|-------------|
| **Factorization Problem** | Security based on difficulty of factoring large n |
| **Trapdoor Function** | Easy with public key, hard without private key |
| **Digital Signatures** | Cryptographic proof of authenticity |
| **Hash-Then-Sign** | Sign hash instead of message directly |
| **Padding Schemes** | Randomize and structure plaintext before encryption |
| **Semantic Security** | Ciphertext reveals nothing about plaintext |
| **Blind Signatures** | Sign without knowing message content |
| **Homomorphic Property** | Mathematical operations on ciphertext |

### Security Analysis

#### Textbook RSA Vulnerabilities
❌ **Deterministic:** Same plaintext → same ciphertext  
❌ **Malleable:** Can manipulate ciphertexts meaningfully  
❌ **Small Message Attack:** If M^e < n, can take e-th root  
❌ **Common Modulus Attack:** Multiple users sharing n  
❌ **Timing Attacks:** Exponentiation time leaks information

#### Secure RSA Requirements
✅ **Large Keys:** 2048+ bits (4096 for long-term)  
✅ **Padding:** Always use OAEP for encryption  
✅ **Random:** Use cryptographically secure RNG  
✅ **Hash:** Always hash before signing  
✅ **Unique:** Different n for each user  
✅ **Constant-Time:** Implementations must not leak timing info

#### Quantum Threat
⚠️ **Shor's Algorithm** (1994): Quantum computers can factor efficiently
- Breaks RSA, Diffie-Hellman, elliptic curves
- Post-quantum cryptography needed (lattice-based, hash-based)
- NIST standardizing quantum-resistant algorithms

### Real-World Applications

**HTTPS/TLS:**
1. Server sends RSA public key in certificate
2. Client encrypts symmetric key with RSA
3. Bulk data encrypted with AES (faster than RSA)
4. Digital signatures verify certificate authenticity

**Code Signing:**
- Software vendors sign code with private key
- OS verifies signature before execution
- Prevents malware impersonation

**Email Security (PGP/S/MIME):**
- Encrypt email with recipient's public key
- Sign email with sender's private key
- Provides confidentiality and authentication

**SSH Authentication:**
- Public key stored on server
- Client proves private key ownership
- No password transmission

### Key Size Recommendations

| Key Size | Security Level | Use Case |
|----------|----------------|----------|
| 1024-bit | **DEPRECATED** | Legacy systems only |
| 2048-bit | ~112-bit security | Current minimum standard |
| 3072-bit | ~128-bit security | Government/financial |
| 4096-bit | ~140-bit security | Long-term secrets |

**Equivalents:**
- 2048-bit RSA ≈ 112-bit symmetric ≈ 224-bit ECC
- 3072-bit RSA ≈ 128-bit symmetric ≈ 256-bit ECC

### Performance Considerations

**RSA is SLOW:**
- Encryption/Signing: ~1000× slower than AES
- Typically used only for key exchange
- Hybrid cryptosystems: RSA + AES

**Optimization:**
- Public exponent e = 65537 (0x10001): fast encryption/verification
- Private operations use Chinese Remainder Theorem (CRT)
- Hardware acceleration (TPM, HSM)

---

## 🛠️ Technologies & Libraries Used

### Programming Language:
- **Python 3.x**

### Key Libraries:
- **PyCryptodome**: RSA, AES, and cryptographic primitives
- **hashlib**: MD5 and SHA-256 hashing
- **random/secrets**: Cryptographically secure randomness
- **argparse**: Command-line interface
- **itertools**: Efficient permutation generation
- **base64**: Encoding for binary data transmission

### Development Tools:
- Jupyter Notebooks (for lab reports and analysis)
- Virtual environments (myenv)
- Git version control

---

## 🎯 Key Concepts Covered

### Cryptographic Principles:
1. **Confidentiality**: Encryption algorithms (shift, PRESENT, RSA)
2. **Integrity**: Hash functions (MD5, SHA-256)
3. **Authentication**: Digital signatures (RSA)
4. **Non-repudiation**: Signature schemes

### Attack Techniques:
- Frequency analysis
- Brute-force attacks
- Dictionary attacks
- Birthday attacks (hashing)
- Ciphertext manipulation
- Pattern analysis (ECB mode)

### Security Concepts:
- Perfect secrecy (OTP)
- Computational security
- Key exchange protocols
- Salt and pepper in password storage
- Padding schemes
- Cryptographic standards compliance

---

## 🚀 Running the Labs

### General Setup:
```bash
# Navigate to specific lab directory
cd "lab X"

# For labs using PyCryptodome (lab 7):
cd "lab 7"
# Activate virtual environment
myenv\Scripts\activate.ps1  # On Windows PowerShell
# or
source myenv/bin/activate  # On Unix/Mac
```

### Example Commands:

**Lab 1 - Shift Cipher:**
```bash
python ex1.py -i input.txt -o output.txt -k 5 -m e
python ex1.py -i output.txt -o decrypted.txt -k 5 -m d
```

**Lab 2 - Frequency Analysis:**
```bash
python ex1.py  # Analyze and decrypt substitution cipher
```

**Lab 3 - Hash Cracking:**
```bash
python ex1.py  # Generate MD5 hash
python ex2.py  # Brute-force MD5 hashes
python ex3.py  # Salt and crack salted hashes
```

**Lab 4 - PRESENT Encryption:**
```bash
python ecb.py -i Tux.pbm -o Tux_enc.pbm -k key.txt -m enc
python ecb.py -i Tux_enc.pbm -o Tux_dec.pbm -k key.txt -m dec
```

**Lab 5 - Galois Field Operations:**
```python
python -i gf2ntemplate.py  # Interactive testing
```

**Lab 6 - Diffie-Hellman:**
```bash
python dhke_template.py  # Run key exchange simulation
```

**Lab 7 - RSA Operations:**
```bash
python ex2.py  # Digital signatures
python ex3.py  # Homomorphic property
python ex4.py  # Blind signatures
python ex5.py  # Complete RSA API
```

---

## 📚 Learning Outcomes

Through these labs, I developed practical skills in:

1. **Cryptographic Implementation**: Built encryption systems from scratch
2. **Security Analysis**: Identified vulnerabilities in cryptographic schemes
3. **Attack Methods**: Performed various cryptanalytic attacks
4. **Best Practices**: Learned proper use of cryptographic libraries
5. **Mathematical Foundations**: Applied number theory and abstract algebra
6. **Protocol Design**: Understood key exchange and authentication protocols
7. **Secure Coding**: Recognized importance of padding, salting, and randomness

---

## 📂 File Descriptions

### Common Files Across Labs:
- `report.ipynb`: Jupyter notebook with detailed analysis and results
- `ex1.py, ex2.py, etc.`: Exercise implementations
- `*_template.py`: Starter code templates
- `*.txt`: Input/output data files
- `myenv/`: Python virtual environment (lab 7)

---

## ⚠️ Security Warnings

**Important**: This code is for educational purposes only. Do not use in production:

- ❌ MD5 is cryptographically broken (use SHA-256 or SHA-3)
- ❌ ECB mode reveals patterns (use CBC, CTR, or GCM)
- ❌ Custom crypto implementations may have vulnerabilities
- ❌ Textbook RSA is insecure (always use OAEP padding)
- ✅ Always use established libraries (e.g., PyCryptodome, cryptography)
- ✅ Follow current security best practices and standards (NIST, OWASP)
- ✅ Use appropriate key sizes (2048+ bit RSA, 128+ bit symmetric)
- ✅ Never reuse IVs or nonces
- ✅ Implement proper key management

---

This work demonstrates understanding of:
- Classical and modern cryptographic algorithms
- Cryptanalysis techniques
- Secure system design principles
- Mathematical foundations of security
- Real-world security implementations

---

*Last Updated: December 2025*
