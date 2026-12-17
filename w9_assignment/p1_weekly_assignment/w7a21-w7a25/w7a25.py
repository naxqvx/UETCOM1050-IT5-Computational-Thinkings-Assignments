def max_sub_num(num,length):
    best=num[:length]
    for i in range(len(num)-length+1):
        temp=num[i:i+length]
        best=max(best,temp)
    return best
s=input()
k=int(input())
print(max_sub_num(s,k))
