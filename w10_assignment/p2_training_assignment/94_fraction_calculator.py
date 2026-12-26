from math import gcd
class Fraction:
    def __init__(self, num, den):
        self.num = num
        self.den = den
    def fraction_reduce(self, num, den):
        if den == 0:
            return None
        if den < 0:
            num, den = -num, -den
        g = gcd(num, den)
        new_num = num // g
        new_den = den // g
        return new_num, new_den
    def add(self, other):
        new_num = self.num * other.den + other.num * self.den
        new_den = self.den * other.den
        return self.fraction_reduce(new_num, new_den)
    def sub(self, other):
        new_num = self.num * other.den - other.num * self.den
        new_den = self.den * other.den
        return self.fraction_reduce(new_num, new_den)
    def mul(self, other):
        new_num = self.num * other.num
        new_den = self.den * other.den
        return self.fraction_reduce(new_num, new_den)
    def div(self, other):
        if other.num == 0:
            print("Cannot divide by zero.")
            return
        new_num = self.num * other.den
        new_den = other.num * self.den
        return self.fraction_reduce(new_num, new_den)
def process(fraction):
    if fraction is None:
        print("ERROR")
        return
    num, den = fraction
    sign = '-' if num < 0 else ''
    num = abs(num)
    if num == 0:
        print(0)
    elif den == 1:
        print(f"{sign}{num}")
    elif num > den:
        quotient = num // den
        remainder = num % den
        print(f"{sign}{quotient},{remainder}/{den}")
    else:
        print(f"{sign}{num}/{den}")
a, b = map(int, input().split())
c, d = map(int, input().split())
f1 = Fraction(a, b)
f2 = Fraction(c, d)
process(f1.add(f2))
process(f1.sub(f2))
process(f1.mul(f2))
process(f1.div(f2))