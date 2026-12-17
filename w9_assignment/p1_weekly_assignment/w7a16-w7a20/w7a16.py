lst=[int(v) for v in input().split()]
freq={}
for v in lst:
    freq[v]=freq.get(v,0)+1
y=0
for v,c in freq.items():
    y+=c if c<v else c-v
if y==0:
    print("Yes")
else:
    print(y)
