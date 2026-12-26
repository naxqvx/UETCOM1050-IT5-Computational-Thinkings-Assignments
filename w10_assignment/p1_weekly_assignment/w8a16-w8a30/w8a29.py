class Time:
    def __init__(self, h, m, s):
        self.h = h
        self.m = m
        self.s = s
    def to_seconds(self):
        return s + m*60 + h*3600
h, m, s = map(int, input().split())
t = Time(h, m, s)
print(t.to_seconds())