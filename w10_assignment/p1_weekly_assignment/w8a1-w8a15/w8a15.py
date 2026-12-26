class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def income(self):
        return self.salary
class Manager(Employee):
    def __init__(self, name, salary, bonus):
        self.name = name
        self.salary = salary
        self.bonus = bonus
    def income(self):
        return int(self.salary) + int(self.bonus)
obj = input()
if obj == "Employee":
    name, salary = map(str, input().split())
    o = Employee(name, salary)
    print(o.income())
else:
    name, salary, bonus = map(str, input().split())
    o = Manager(name, salary, bonus)
    print(o.income())