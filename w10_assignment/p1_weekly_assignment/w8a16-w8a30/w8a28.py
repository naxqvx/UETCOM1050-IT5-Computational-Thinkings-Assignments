class Counter:
    def __init__(self):
        self.count = 0
    def inc(self):
        self.count += 1
    def dec(self):
        self.count -= 1
    def value(self):
        return self.count
n = int(input())
cmds = [str(s) for s in input().split()]
c = Counter()
for op in cmds:
    if op == "INC":
        c.inc()
    else:
        c.dec()
print(c.value())