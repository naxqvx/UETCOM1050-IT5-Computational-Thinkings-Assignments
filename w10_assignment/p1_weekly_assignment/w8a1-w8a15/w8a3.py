class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def isTheOriginPoint(self):
        return self.x == 0 and self.y == 0
    def isOnTheHorizontalAxis(self):
        return self.y == 0
    def isOnTheVerticalAxis(self):
        return self.x == 0
    def getDistance(self):
        return (self.x**2 + self.y**2)**0.5
x, y = map(int, input().split())
p = Point(x, y)
if p.isTheOriginPoint():
    print("M is the origin point")
else:
    print("M is not the origin point")
    if p.isOnTheHorizontalAxis():
        print("M is on the horizontal axis")
    elif p.isOnTheVerticalAxis():
        print("M is on the vertical axis")
    print(f"Distance from the origin point to M: {p.getDistance():.2f}")