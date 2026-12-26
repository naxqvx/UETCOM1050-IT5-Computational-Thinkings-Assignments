class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def describe(self):
        return self.name, self.age
class Student(Person):
    def __init__(self, name, age, school):
            self.name = name
            self.age = age
            self.school = school
    def describe(self):
        return self.name, self.age, self.school
obj = input()
if obj == "Person":
    name, age = map(str, input().split())
    o = Person(name, age)
    print(o.describe())
else:
    name, age, school = map(str, input().split())
    o = Student(name, age, school)
    print(o.describe())