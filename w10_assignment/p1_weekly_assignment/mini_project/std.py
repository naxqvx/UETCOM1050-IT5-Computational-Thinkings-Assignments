class Student:
    def __init__(self, studentID, name, school):
        self.studentID = studentID
        self.name = name
        self.school = school
        self.scoreboard = {}
    def add_score(self, subject, score):
        if not 0 <= score <= 10:
            raise ValueError("Score must in range of 0 to 10.")
        self.scoreboard[subject] = score
    def avg(self):
        if not self.scoreboard:
            return None
        return sum(list(self.scoreboard.values())) // len(self.scoreboard)
    def rank(self):
        if self.avg() == None:
            return "The scoreboard is not available."
        if self.avg() >= 8:
            return "Excellent"
        if self.avg() >= 6.5:
            return "Good"
        if self.avg() >= 5:
            return "Average"
        return "Poor"
    def describe(self):
        avg_text = "-" if self.avg() == None else f"{self.avg}"
        return (f"Student ID: {self.studentID} | Name: {self.name} | School: {self.school} | Average score: {avg_text} | Ranking: {self.rank()}")
q = int(input())    #số lượng học sinh cần quản lý
for i in range(q):
    studentID = input("Student ID: ").strip()
    name = input("Name: ").strip()
    school = input("School: ").strip()
    std = Student(studentID, name, school)
    while True:
        subject = input().strip()
        if not subject:
            break
        try:
            std.add_score(subject, float(input("Score: ")))
        except ValueError:
            print("The score is invalid, please type in again.")
    print(std.describe())