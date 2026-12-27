class Student:
    def __init__(self, name):
        self.name = name
    def add_score(self):
        dict = {}
    def avg(self):
        return sum(list(dict.values())) // len(dict)
    def rank(self):
        if self.avg() >= 8:
            return "Excellent"
        if self.avg() >= 6.5:
            return "Good"
        if self.avg() >= 5:
            return "Average"
        return "Poor"
name = input()

