import math
class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    def __sub__(self, other):
        return Point(self.x - other.x,
                     self.y - other.y,
                     self.z - other.z)
    def dot(self, other):
        return self.x*other.x + self.y*other.y + self.z*other.z
    def cross(self, other):
        return Point(self.y*other.z - self.z*other.y,
                     self.z*other.x - self.x*other.z,
                     self.x*other.y - self.y*other.x)
    def absolute(self):
        return math.sqrt(self.dot(self))
def plane_angle(a, b, c, d):
    x = (b - a).cross(c - b)
    y = (c - b).cross(d - c)
    length = x.absolute() * y.absolute()
    cos_phi = x.dot(y) / length
    cos_phi = max(-1.0, min(1.0, cos_phi))
    return math.degrees(math.acos(cos_phi))
points = []
for i in range(4):
    x, y, z = map(float, input().split())
    p = Point(x, y, z)
    points.append(p)
print(f"{plane_angle(*points):.2f}")