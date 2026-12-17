str=input().split()
res=[]
for word in str:
    if not res or res[-1]!=word:
        res.append(word)
print(res)
