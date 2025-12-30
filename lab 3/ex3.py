import hashlib
import time
import random
import string
import itertools

start_time = time.time()

#creating the salted hash 
with open("ex2_hash.txt") as f:
    lines = set(line.strip() for line in f)

with open("salted6.txt", "w") as salted_file, open("plain6.txt", "w") as plain_file:
    for line in lines:
        salt = random.choice(string.ascii_lowercase)
        salted_line = line + salt
        salted_hash = hashlib.md5(salted_line.encode()).hexdigest()

        salted_file.write(f"{salted_hash},{salt}\n")
        plain_file.write(salted_line + "\n")

end_time = time.time()
generation_time = end_time - start_time
print(f" Salted hashes generated in: {generation_time:.6f} seconds")


#cracking the salted hash
crack_start = time.time()

# load hashes and their salts
target_hashes = {}
with open("salted6.txt") as f:
    for line in f:
        hash_val, salt = line.strip().split(",")
        target_hashes[hash_val] = salt

charset = string.ascii_lowercase + string.digits
salts = string.ascii_lowercase

cracked_count = 0

for combo in itertools.product(charset, repeat=5):
    base = ''.join(combo)

    for salt in salts:
        candidate = base + salt
        h = hashlib.md5(candidate.encode()).hexdigest()

        if h in target_hashes and salt == target_hashes[h]:
            cracked_count += 1
            print(f"Cracked: {h} → {base} (salt: {salt})")

            if cracked_count == len(target_hashes):
                break
    if cracked_count == len(target_hashes):
        break

crack_end = time.time()
cracking_time = crack_end - crack_start
average_time = cracking_time / cracked_count


print(f"Total cracked: {cracked_count}")
print(f"Cracking time: {cracking_time:.2f} seconds")
print(f"Average time per hash: {average_time:.2f} seconds")
