class Triangle:
    def __init__(self, Edge1, Edge2, Edge3):
        self.Edge1 = Edge1
        self.Edge2 = Edge2
        self.Edge3 = Edge3
    def getArea(self):
        if not self.Edge1 + self.Edge2 > self.Edge3:
            return "invalid"
        p = (self.Edge1 + self.Edge2 + self.Edge3) / 2
        S = (p * (p - self.Edge1) * (p - self.Edge2) * (p - self.Edge3))**0.5
        return S
e1, e2, e3 = map(int, input().split())
if not e1 + e2 > e3:
    print("invalid")
else:
    t = Triangle(e1, e2, e3)
    print(f"{t.getArea():.2f}")