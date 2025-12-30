#!/usr/bin/env python3

# Import libraries
import sys
import argparse
import string

def shiftcipher(text, key, mode):
    chars = string.printable
    result = ""

    if key < 1 or key >= len(chars):
        print("key is too long")
        sys.exit(1)

    if mode.lower() != "e" and mode.lower() != "d":
        print("mode must be e for encryption or d for decryption")
        sys.exit(1)


    for char in text:
        if char in chars:
            index = chars.index(char)
            if mode == "e":
                new_index = (index + key) % len(chars)
            elif mode == "d":
                new_index = (index - key) % len(chars)
            else: 
                print("Invalid mode")

            result += chars[new_index]
        else:
            result += char

    return result
    


# our main function
if __name__ == "__main__":
    # set up the argument parser
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", dest="filein", help="input file")
    parser.add_argument("-o", dest="fileout", help="output file")
    parser.add_argument("-k", dest="key", help="key")
    parser.add_argument("-m", dest="mode", help="mode")

    # parse our arguments
    args = parser.parse_args()
    filein = args.filein
    fileout = args.fileout
    key = int(args.key)
    mode = args.mode

    with open(filein, mode="r", encoding="utf-8", newline="\n") as fin:
        text = fin.read()

    result = shiftcipher(text, key, mode)
    fout = open(fileout, mode="w", encoding="utf-8", newline="\n")  # write mode
    fout.write(result)
    fout.close()




    # all done
