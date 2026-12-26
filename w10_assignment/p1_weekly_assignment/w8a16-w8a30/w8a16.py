class Shape:
    def __init__(self):
        pass
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius**2
s = input()
if s == "RECTANGLE":
    w, h = map(float, input().split())
    obj = Rectangle(w, h)
    print(f"{obj.area():.2f}")
else:
    r = float(input())
    obj = Circle(r)
    print(f"{obj.area():.2f}")