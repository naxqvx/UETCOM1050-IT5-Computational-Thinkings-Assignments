strict=True
def ok(a,b):
    return a<b if strict else a<=b
vec=[int(v) for v in input().split()]
n=len(vec)
if n==0:
    print(0)
else:
    dp=[1]*n
    trace=[-1]*n
    for i in range(n):
        for j in range(i):
            if ok(vec[j],vec[i]) and dp[j]+1>dp[i]:
                dp[i]=dp[j]+1
                trace[i]=j
    end=0
    for i in range(n):
        if dp[i]>dp[end]:
            end=i
    res=[]
    while end!=-1:
        res.append(vec[end])
        end=trace[end]
    res.reverse()
    print(*res)
