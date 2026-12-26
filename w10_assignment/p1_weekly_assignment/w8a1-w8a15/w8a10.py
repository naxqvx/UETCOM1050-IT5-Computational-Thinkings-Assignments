class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
class Library:
    def __init__(self):
        self.lib = []
    def add(self, book):
        self.lib.append(book)
    def count_by_author(self, name):
        cnt = 0
        for book in self.lib:
            if book.author == name:
                cnt += 1
        return cnt
    def find_by_year(self, y):
        cnt = 0
        for book in self.lib:
            if book.year == y:
                cnt += 1
        return cnt
n = int(input())
l = Library()
while n != 0:
    cmd, temp = map(str, input().split())
    if cmd == "ADD":
        title, author, year = temp.split(";")
        b = Book(title, author, year)
        l.add(b)
        n -= 1
    elif cmd == "COUNT":
        name = temp
        print(l.count_by_author(name))
        n -= 1
    elif cmd == "COUNTYEAR":
        y = temp
        print(l.find_by_year(y))
        n -= 1