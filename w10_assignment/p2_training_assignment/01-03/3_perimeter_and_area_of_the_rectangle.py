class Rectangle:
    def perimeter(self, width, height):
        return 2*(width + height)
    def area(self, width, height):
        return width * height
a, b = map(int, input().split())
r = Rectangle()
print(r.perimeter(a, b), r.area(a,b))