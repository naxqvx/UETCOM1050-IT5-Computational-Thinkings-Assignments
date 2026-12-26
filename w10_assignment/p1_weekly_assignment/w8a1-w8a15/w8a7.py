from math import gcd
class Fraction:
    def __init__(self, num, den):
        self.num = num
        self.den = den
        if self.den < 0:
            self.num, self.den = -self.num, -self.den
        g = gcd(self.num, self.den)
        self.num //= g
        self.den //= g
    def add(self, other):
        new_num = self.num * other.den + other.num * self.den
        new_den = self.den * other.den
        return Fraction(new_num, new_den)
    def sub(self, other):
        new_num = self.num * other.den - other.num * self.den
        new_den = self.den * other.den
        return Fraction(new_num, new_den)
    def mul(self, other):
        new_num = self.num * other.num
        new_den = self.den * other.den
        return Fraction(new_num, new_den)
    def div(self, other):
        if other.num == 0:
            print("Cannot divide by zero.")
            return
        new_num = self.num * other.den
        new_den = other.num * self.den
        return Fraction(new_num, new_den)
a, b, op, c, d = map(str, input().split())
f = Fraction()
f1 = Fraction(int(a), int(b))
f2 = Fraction(int(c), int(d))
if op == "+":
    print(f.add(f1, f2))
elif op == "-":
    print(f.sub(f1, f2))
elif op == "*":
    print(f.mul(f1, f2))
else:
    print(f.div(f1, f2))