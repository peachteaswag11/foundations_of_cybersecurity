import hashlib
import time
import itertools


start_time = time.time()

characters = "abcdefghijklmnopqrstuvwxyz0123456789"

with open("hash5.txt") as f:
    hashes = set(line.strip() for line in f)

decrypted = {}

# Brute-force all 5-character combinations
for c in itertools.product(characters, repeat=5):
    word = ''.join(c)
    h = hashlib.md5(word.encode()).hexdigest()

    if h in hashes:
        decrypted[h] = word
        if len(decrypted) == len(hashes):
            break

# End timing
end_time = time.time()
total_time = end_time - start_time
average_time = total_time / len(decrypted)

with open("ex2_hash.txt", "w") as f:
    for h, word in decrypted.items():
        f.write(f"{word}\n")

# Print timing info
print(f"Total time: {total_time:.2f} seconds")
print(f"Average time per string: {average_time:.2f} seconds")