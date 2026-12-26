class Polygon:
    def __init__(self):
        pass
    def perimeter(self):
        pass
class Triangle(Polygon):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    def perimeter(self):
        return self.a + self.b + self.c
a, b, c = map(int, input().split())
t = Triangle(a, b, c)
print(t.perimeter())