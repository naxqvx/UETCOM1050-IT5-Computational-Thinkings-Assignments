class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def add(self):
        return self.a + self.b
    def sub(self):
        return self.a - self.b
    def mul(self):
        return self.a * self.b
    def div(self):
        if self.b == 0:
            return None
        return self.a / self.b
    def power(self):
        return self.a**self.b
    def mod(self):
        return self.a % self.b
    def set_number(self):
        num1, num2 = map(int, input().split())
        self.a, self.b = num1, num2
x, y = map(int, input("Type two numbers you desired: ").split())
c = Calculator(x, y)
while True:
    print("      =====MENU=====      ")
    print("Which operation do you want to do with ? (type from 1 to 7)")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Mod")
    print("7. Set numbers")
    line = input()
    if line == "1":
        print(f"Done! The sum of two numbers is: {c.add()}")
    elif line == "2":
        print(f"Done! The difference of two numbers is: {c.sub()}")
    elif line == "3":
        print(f"Done! The product of two numbers is: {c.mul()}")
    elif line == "4":
        while c.div() == None:
            print("Invalid input! Avoid letting the second input is 0...")
            x, y = map(int, input("New input: ").split())
        print(f"Done! The quotient of two number is: {c.div()}")
    elif line == "5":
        print(f"Done! First number to the power of second number is: {c.power()}")
    elif line == "6":
        print(f"Done! The mod of two number is: {c.mod()}")
    elif line == "7":
        x, y = c.set_number()
        print("Done! Your new two numbers is: ", x, y)
    else:
        line = input("Invalid input! You will have to type it again: ")
    print("Do you want to leave? (Yes/No)")
    status = input()
    if status == "yes" or status == "Yes" or status == "YES":
        break