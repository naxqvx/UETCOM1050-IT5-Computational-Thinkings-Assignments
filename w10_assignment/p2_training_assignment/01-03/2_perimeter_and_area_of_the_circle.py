class Circle:
    def perimeter(self, radius):
        return 2 * 3.14 * radius
    def area(self, radius):
        return 3.14 * radius**2
r = int(input())
c = Circle()
print(c.perimeter(r), c.area(r))