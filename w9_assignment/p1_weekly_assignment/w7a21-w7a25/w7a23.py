def is_delimiter(char):
    return not char.isalpha()
def is_name(str):
    return len(str)>=2 and str[0].isupper() and str[1:].islower()
def delimiting(txt):
    names=[]
    tmp=""
    for char in txt+" ":
        if is_delimiter(char):
            if tmp and is_name(tmp):
                names.append(tmp)
            tmp=""
        else:
            tmp+=char
    return names
line=input()
res=delimiting(line)
print(len(res))
