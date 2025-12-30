#!/usr/bin/env python3

import sys
import argparse

def detect_file_type(data):
    headers = {
        b'\x89PNG\r\n\x1a\n': 'png',
        b'%PDF': 'pdf',
        b'GIF87a': 'gif',
        b'GIF89a': 'gif',
        b'\xFF\xD8\xFF': 'jpg',
        b'PK\x03\x04': 'zip',
    }
    for signature, ext in headers.items():
        if data.startswith(signature):
            return ext
    return None

def binaryshiftcipher(data, key, mode):
    if not (0 <= key <= 255):
        print("key is too long")
        sys.exit(1)

    if mode.lower() not in ("e", "d"):
        print("mode must be e for encryption or d for decryption")
        sys.exit(1)

    result = bytearray()
    for byte in data:
        shift = (byte + key) % 256 if mode.lower() == "e" else (byte - key) % 256
        result.append(shift)

    return bytes(result)

# our main function
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", dest="filein", help="input file")
    parser.add_argument("-o", dest="fileout", help="output file")
    parser.add_argument("-k", dest="key", help="key")
    parser.add_argument("-m", dest="mode", help="mode")
    args = parser.parse_args()

    filein = args.filein
    fileout = args.fileout
    mode = args.mode.lower()

    with open(filein, "rb") as fin:
        data = fin.read()

    if mode == "brute":
        for key in range(256):
            result = binaryshiftcipher(data, key, "d")
            ext = detect_file_type(result)
            if ext:
                with open(f"flag.{ext}", "wb") as fout:
                    fout.write(result)
                print(f"Success! File type: {ext.upper()}, Key = {key}")
                sys.exit(0)
        print("No known file type detected with any key.")
        sys.exit(1)

    elif mode in ("e", "d"):
        if args.key is None:
            print("Key is required for mode 'e' or 'd'")
            sys.exit(1)
        key = int(args.key)
        result = binaryshiftcipher(data, key, mode)
        with open(fileout, "wb") as fout:
            fout.write(result)
    else:
        print("Invalid mode")
        sys.exit(1)
