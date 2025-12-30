#!/usr/bin/env python3

import argparse
from collections import Counter

def getInfo(headerfile):
    with open(headerfile, 'rb') as f:
        magic   = f.readline()      
        comment = f.readline()      
        dims    = f.readline()       
    header = magic + comment + dims
    #parse width, height
    parts = dims.strip().split()
    width, height = map(int, parts)
    return header, width, height

def extract(infile,outfile,headerfile):
    # get header + image size
    header, width, height = getInfo(headerfile)

    # read ciphertext bytes
    with open(infile, 'rb') as f:
        data = f.read()

    # split into 8-byte blocks
    blocks = [data[i:i+8] for i in range(0, len(data), 8)]

    # find the most frequent ciphertext block → corresponds to plaintext '0'*8 (white)
    freq = Counter(blocks)
    white_block, _ = freq.most_common(1)[0]

  
    blocks_per_row = width // 8

    with open(outfile, 'wb') as out:
        out.write(header)
        for row in range(height // 8):
            for _ in range(8):                   # each of the 8 sub-rows
                line = []
                for col_block in range(blocks_per_row):
                    blk = blocks[row*blocks_per_row + col_block]
                    bit = '0' if blk == white_block else '1'
                    
                    line.extend([bit] * 8)
                out.write((' '.join(line) + '\n').encode('ascii'))
    return True

if __name__=="__main__":
    parser=argparse.ArgumentParser(description='Extract PBM pattern.')
    parser.add_argument('-i', dest='infile',help='input file, PBM encrypted format')
    parser.add_argument('-o', dest='outfile',help='output PBM file')
    parser.add_argument('-hh', dest='headerfile',help='known header file')

    args=parser.parse_args()
    infile=args.infile
    outfile=args.outfile
    headerfile=args.headerfile

    print('Reading from: %s'%infile)
    print('Reading header file from: %s'%headerfile)
    print('Writing to: %s'%outfile)

    success=extract(infile,outfile,headerfile)

            
