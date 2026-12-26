class Rectangle:
    def __init__(self, width, height, k):
        self.width = width
        self.height = height
        self.k = k
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
    def scale(self):
        self.width *= k
        self.height *= k
w, h, k = map(float, input().split())
r = Rectangle(w, h, k)
r.scale()
print(f"Area: {r.area():.2f}")
print(f"Perimeter: {r.perimeter():.2f}")