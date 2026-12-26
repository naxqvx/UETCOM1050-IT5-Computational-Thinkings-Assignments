class Date:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year
    def isValid(self):
        if self.year < 1:
            return False
        if self.month < 1 or self.month > 12:
            return False
        if (self.year % 400 == 0) or (self.year % 4 == 0 and self.year % 100 != 0):
            if self.month == 2 and (self.day < 1 or self.day > 29):
                return False
        if self.month in [1, 3, 5, 7, 8, 10, 12] and (self.day < 1 or self.day > 31):
            return False
        if self.month in [2, 4, 6, 9, 11] and (self.day < 1 or self.day > 30):
            return False
        return True
    def theNextDay(self):
        if self.month in [4, 6, 9, 11]:
            last = 30
        elif self.month == 2:
            y = self.year
            leap = y % 400 == 0 or (y % 4 == 0  and y % 100 == 0)
            last = 29 if leap else 28
        else:
            last = 31
        if self.day < last:
            self.day += 1
        else:
            self.day = 1
            if self.month < 12:
                self.month += 1
            else:
                self.month = 1
                self.year += 1
        print(f"{self.day:02d}/{self.month:02d}/{self.year:04d}")
line = input()
day, month, year = map(int, line.split("/"))
d = Date(day, month, year)
if not d.isValid():
    print("INVALID")
else:
    d.theNextDay()