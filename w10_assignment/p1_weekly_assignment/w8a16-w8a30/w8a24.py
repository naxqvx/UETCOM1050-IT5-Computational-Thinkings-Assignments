class Polynomial:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    def evaluate(self, x):
        return self.a * x**2 + self.b * x + self.c
a, b, c, x = map(int, input().split())
pol = Polynomial(a, b, c)
print(pol.evaluate(x))