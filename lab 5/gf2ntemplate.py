

import copy
class Polynomial2:
    def __init__(self,coeffs):
        while len(coeffs) > 1 and coeffs[-1] == 0:
            coeffs.pop() #trimm the 0
        self.coeffs = coeffs

    def add(self,p2):
        max_len = max(len(self.coeffs), len(p2.coeffs))
        result = []
        for i in range(max_len):
            a = self.coeffs[i] if i < len(self.coeffs) else 0
            b = p2.coeffs[i] if i < len(p2.coeffs) else 0
            result.append(a ^ b)  # XOR for GF(2)
        return Polynomial2(result) #returns new polynomial

    def sub(self,p2):
        return self.add(p2)  # same as add in GF(2)

    def mul(self,p2,modp=None):
        result = [0] * (len(self.coeffs) + len(p2.coeffs) - 1)
        for i, a in enumerate(self.coeffs):
            for j, b in enumerate(p2.coeffs):
                result[i + j] ^= a & b #AND then XOR into place
        result_poly = Polynomial2(result)
        if modp is not None:
            _,remainder = result_poly.div(modp)
            return remainder #return reducced polynomial
        return result_poly

    def div(self,p2):
        #divide this polynomial by p2 using long division
        dividend = self.coeffs[:]
        divisor = p2.coeffs[:]
        quotient = [0] * (len(dividend) - len(divisor) + 1)

        while len(dividend) >= len(divisor):
            shift = len(dividend) - len(divisor)
            quotient[shift] = 1

            # subtract divisor * x^shift from dividend
            for i in range(len(divisor)):
                dividend[i + shift] ^= divisor[i] #subtract using XOR

            # remove leading zeros
            while len(dividend) > 0 and dividend[-1] == 0:
                dividend.pop()

        return Polynomial2(quotient), Polynomial2(dividend)

    def __str__(self): #to make it readable string
        terms = []
        for i, coef in enumerate(self.coeffs):
            if coef:
                if i == 0:
                    terms.append("1")
                elif i == 1:
                    terms.append("x")
                else:
                    terms.append(f"x^{i}")
        return " + ".join(reversed(terms)) if terms else "0"

    def getInt(p):
        result = 0
        for i, bit in enumerate(p.coeffs):
            result += (bit << i)  # same as bit * 2^i
        return result


class GF2N:
    affinemat=[[1,0,0,0,1,1,1,1],
               [1,1,0,0,0,1,1,1],
               [1,1,1,0,0,0,1,1],
               [1,1,1,1,0,0,0,1],
               [1,1,1,1,1,0,0,0],
               [0,1,1,1,1,1,0,0],
               [0,0,1,1,1,1,1,0],
               [0,0,0,1,1,1,1,1]]

    def __init__(self,x,n=8,ip=Polynomial2([1,1,0,1,1,0,0,0,1])):
        self.n = n
        self.p = Polynomial2([int(b) for b in bin(x)[2:].zfill(n)][::-1])  # turn x into bit listtt
        self.ip = ip #irreducuble polynomial used for field reduction

    def add(self,g2):
        return GF2N((self.p.add(g2.p)).getInt(), self.n, self.ip) #add 2 elements (same as XOR)

    def sub(self,g2):
        return GF2N((self.p.sub(g2.p)).getInt(), self.n, self.ip) #same as add
    
    def mul(self,g2):
        product = self.p.mul(g2.p, self.ip) #multiply 2 elements with subtraction
        return GF2N(product.getInt(), self.n, self.ip)

    def div(self,g2):
        q, r = self.p.div(g2.p) #divide 2 elements
        return GF2N(q.getInt(), self.n, self.ip), GF2N(r.getInt(), self.n, self.ip)

    def getPolynomial2(self):
        return self.p

    def __str__(self):
        return str(self.p.getInt())

    def getInt(self):
        return self.p.getInt()

    def mulInv(self):
        g, x, _ = extended_euclid(self.p, self.ip)
        if g.getInt() != 1:
            raise ValueError("No multiplicative inverse exists.")
        return GF2N(x.getInt(), self.n, self.ip)

    def affineMap(self):
         # get 8-bit input vector (least significant bit first)
        x = self.p.coeffs[:]
        x += [0] * (8 - len(x))  # pad to 8 bits if neededd

        result = []
        for row in GF2N.affinemat:
            bit = 0
            for i in range(8):
                bit ^= row[i] & x[i]  # dot product in GF(2)
            result.append(bit)

        # XOR with 0x63 -> 0b01100011 -> reversed = [1, 1, 0, 0, 0, 1, 1, 0]
        c = [1, 1, 0, 0, 0, 1, 1, 0]
        result = [result[i] ^ c[i] for i in range(8)]

        return GF2N(Polynomial2(result).getInt(), self.n, self.ip)


def extended_euclid(A, B):
        #recursive algo to find multiplicative inv of a polynomial.. yeah
        if B.getInt() == 0:
            return A, Polynomial2([1]), Polynomial2([0])
    
        q, r = A.div(B)
        g, x1, y1 = extended_euclid(B, r)
        x = y1
        y = x1.sub(q.mul(y1))
        return g, x, y


    
print ('\nTest 1')
print ('======')
print ('p1=x^5+x^2+x')
print ('p2=x^3+x^2+1')
p1=Polynomial2([0,1,1,0,0,1])
p2=Polynomial2([1,0,1,1])
p3=p1.add(p2)
print ('p3= p1+p2 = ',p3)

print ('\nTest 2')
print ('======')
print ('p4=x^7+x^4+x^3+x^2+x')
print ('modp=x^8+x^7+x^5+x^4+1')
p4=Polynomial2([0,1,1,1,1,0,0,1])
# modp=Polynomial2([1,1,0,1,1,0,0,0,1])
modp=Polynomial2([1,0,0,0,1,1,0,1,1])
p5=p1.mul(p4,modp)
print ('p5=p1*p4 mod (modp)=',p5)

print ('\nTest 3')
print ('======')
print ('p6=x^12+x^7+x^2')
print ('p7=x^8+x^4+x^3+x+1')
p6=Polynomial2([0,0,1,0,0,0,0,1,0,0,0,0,1])    
p7=Polynomial2([1,1,0,1,1,0,0,0,1])
p8q,p8r=p6.div(p7)
print ('q for p6/p7=',p8q)
print ('r for p6/p7=',p8r)

####
print ('\nTest 4')
print ('======')
g1=GF2N(100)
g2=GF2N(5)
print ('g1 = ',g1.getPolynomial2())
print ('g2 = ',g2.getPolynomial2())
g3=g1.add(g2)
print ('g1+g2 = ',g3)

print ('\nTest 5')
print ('======')
ip=Polynomial2([1,1,0,0,1])
print ('irreducible polynomial',ip)
g4=GF2N(0b1101,4,ip)
g5=GF2N(0b110,4,ip)
print ('g4 = ',g4.getPolynomial2())
print ('g5 = ',g5.getPolynomial2())
g6=g4.mul(g5)
print ('g4 x g5 = ',g6.p)

print ('\nTest 6')
print ('======')
g7=GF2N(0b1000010000100,13,None)
g8=GF2N(0b100011011,13,None)
print ('g7 = ',g7.getPolynomial2())
print ('g8 = ',g8.getPolynomial2())
q,r=g7.div(g8)
print ('g7/g8 =')
print ('q = ',q.getPolynomial2())
print ('r = ',r.getPolynomial2())

print ('\nTest 7')
print ('======')
ip=Polynomial2([1,1,0,0,1])
print ('irreducible polynomial',ip)
g9=GF2N(0b101,4,ip)
print ('g9 = ',g9.getPolynomial2())
print ('inverse of g9 =',g9.mulInv().getPolynomial2())

print ('\nTest 8')
print ('======')
ip=Polynomial2([1,1,0,1,1,0,0,0,1])
print ('irreducible polynomial',ip)
g10=GF2N(0xc2,8,ip)
print ('g10 = 0xc2')
g11=g10.mulInv()
print ('inverse of g10 = g11 =', hex(g11.getInt()))
g12=g11.affineMap()
print ('affine map of g11 =',hex(g12.getInt()))
