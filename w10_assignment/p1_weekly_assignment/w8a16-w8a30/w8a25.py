class PolynomialSum:
    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
    def sum_str(self):
        m = self.a + self.c
        n = self.b + self.d
        if m == 0:
            return str(n)
        if n == 0:
            return str(m) + "x"
        sign = "-" if n < 0 else ""
        n = abs(n)
        return str(m) + "x " + sign + str(n)
a, b, c, d = map(int, input().split())
pol = PolynomialSum(a, b, c, d)
print(pol.sum_str())