class Polynomial:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def evaluate(self, x):
        return self.a * x + self.b
a, b, x = map(int, input().split())
pol = Polynomial(a, b)
print(pol.evaluate(x))