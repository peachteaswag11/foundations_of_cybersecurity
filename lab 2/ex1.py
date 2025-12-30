import string
from collections import Counter

with open("story_cipher.txt") as f:
    text = f.read()

# to get the frequency
freq = Counter(text)
for char, count in freq.most_common():
    if char.isalpha():
        print(f"{char}: {count}")


substitution_map = {
    'U': 'e',
    'J': 't',
    'Y': 'i',
    'C': 'm',
    'E': 'o',
    'Q': 'a',
    'I': 's',
    'X': 'h',
    'H': 'r',
    'V': 'f',
    'M': 'w',
    'L': 'v',
    'D': 'n',
    'R': 'b',
    'T': 'd',
    'S': 'c',
    'K': 'u',
    'W': 'g',
    'B': 'l',
    'O': 'y',
    'F': 'p',
    'A': 'k',
    'N': 'x',
    'Z': 'j',
    'P': 'z'
}


decrypted_text = ''.join(substitution_map.get(c, c) for c in text)

with open("solution.txt", "w") as f:
    f.write(decrypted_text)