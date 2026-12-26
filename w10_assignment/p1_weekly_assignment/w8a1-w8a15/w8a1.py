class Cylinder:
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height
    def area(self):
        return 2 * 3.14 * self.radius * (self.radius + self.height)
    def volume(self):
        return 3.14 * self.height * self.radius**2
r, h = map(float, input().split())
c = Cylinder(r, h)
a = c.area()
v= c.volume()
print(f"Area: {a:.2f}")
print(f"Volume: {v:.2f}")