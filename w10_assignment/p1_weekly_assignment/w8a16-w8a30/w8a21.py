class Printer:
    def print_value(self, x):
        print(x)
class BinaryPrinter(Printer):
    def print_value(self, x):
        res = ""
        while x > 0:
            res += str(x % 2)
            x //= 2
        print(res[::-1])
n = int(input())
bp = BinaryPrinter()
bp.print_value(n)