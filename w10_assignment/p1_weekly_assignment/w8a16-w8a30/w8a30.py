class Stack:
    def __init__(self):
        self.st = []
    def push(self, x):
        self.st.append(x)
    def pop(self):
        self.st.pop()
    def top(self):
        return self.st[-1]
n = int(input())
st = Stack()
for i in range(n):
    temp = input()
    if "PUSH" in temp:
        cmd, x = temp.split()
        st.push(x)
    elif temp == "POP":
        st.pop()
    else:
        print(st.top())