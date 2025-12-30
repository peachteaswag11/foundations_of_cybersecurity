from PIL import Image

def main():

    with open('recovered.pbm', 'r') as f:
        lines = [l.strip() for l in f if l.strip()]

   
    idx = 0
    if lines[idx].upper() == 'P1':
        idx += 1
    while lines[idx].startswith('#'):
        idx += 1

    
    w, h = map(int, lines[idx].split())
    idx += 1

    
    pixels = []
    for line in lines[idx:]:
       
        for token in line.split():
            pixels.extend(list(token))
 

  
    img = Image.new('L', (w, h))
    for i, bit in enumerate(pixels):
        x = i % w
        y = i // w
        # PBM '0' is white, '1' is black
        img.putpixel((x, y), 255 if bit == '0' else 0)

    outname = 'recovered.png'
    img.save(outname)
    print(f"Wrote {outname}")

if __name__ == '__main__':
    main()
