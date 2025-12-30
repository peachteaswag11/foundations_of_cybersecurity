
import random
def square_multiply(a,x,n):
    result = 1
    base = a % n
    exponent = x

    while exponent > 0:
        if (exponent % 2) == 1:
            result = (result * base) % n
        base = (base * base) % n
        exponent = exponent // 2
    return result

def miller_rabin(n, a):
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //=2
        r+= 1

    x = square_multiply(a,d,n)
    if x == 1 or x == n - 1:
        return True
    
    for i in range(1,r):
        x = (x * x) % n
        if x == n -1:
            return True

    return False

def gen_prime_nbits(n):
    while True:
        candidate = random.getrandbits(n)
        if candidate % 2 == 0:
            candidate += 1


        is_prime = True
        bases = [2,3,5,7,11]
        for a in bases:
            if not miller_rabin(candidate, a):
                is_prime = False
                break

        if is_prime:
            return candidate

if __name__=="__main__":
    print('Is 561 a prime?')
    print(miller_rabin(561,2))
    print('Is 27 a prime?')
    print(miller_rabin(27,2))
    print('Is 61 a prime?')
    print(miller_rabin(61,2))

    print('Random number (100 bits):')
    print(gen_prime_nbits(100))
    print('Random number (80 bits):')
    print(gen_prime_nbits(80))
