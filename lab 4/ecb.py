#!/usr/bin/env python3

#!/usr/bin/env python3
import argparse
from present import present, present_inv

def ecb(infile, outfile, keyfile, mode):
    #Read the 80-bit key (hex) from keyfile
    with open(keyfile, 'r') as kf:
        key = int(kf.read().strip(), 16)

    #Process infile in 64-bit (8-byte) blocks, zero-pad final block
    with open(infile, 'rb') as fin, open(outfile, 'wb') as fout:
        while True:
            block = fin.read(8)
            if not block:
                break
            if len(block) < 8:
                block = block.ljust(8, b'\x00')
            val = int.from_bytes(block, 'big')
            # 3. Encrypt or decrypt
            if mode == 'enc':
                out_val = present(val, key)
            else:
                out_val = present_inv(val, key)
            fout.write(out_val.to_bytes(8, 'big'))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ECB mode with PRESENT cipher")
    parser.add_argument('-i', '--infile',  required=True, help="input file path")
    parser.add_argument('-o', '--outfile', required=True, help="output file path")
    parser.add_argument('-k', '--keyfile', required=True, help="file containing 20-hex-digit key")
    parser.add_argument('-m', '--mode',    required=True, choices=['enc', 'dec'],
                        help="enc = encrypt, dec = decrypt")
    args = parser.parse_args()

    ecb(args.infile, args.outfile, args.keyfile, args.mode)


