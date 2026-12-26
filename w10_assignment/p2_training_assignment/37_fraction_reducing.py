from math import gcd
class Fraction:
    def __init__(self, den, num):
        self.den = den
        self.num = num
    def fraction_reduce(self):
        g = gcd(self.num, self.den)
        new_num = self.num // g
        new_den = self.den // g
        if self.den < 0:
            self.num, self.den = -self.num, -self.den
        if self.den == 1:
            return self.num
        if self.num == 0:
            return 0
        return str(self.num) + "/" + str(self.den)
t, m = map(int, input().split())
f = Fraction(t, m)
print(f.fraction_reduce())