class Square:
    def perimeter(self, length):
        return 4 * length
    def area(self, length):
        return length**2
a = int(input())
sq = Square()
print(sq.perimeter(a), sq.area(a))