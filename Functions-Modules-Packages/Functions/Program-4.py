def cnt(s):
    u=0
    l=0
    for i in s:
        if i.isupper():
            u+=1
        elif i.islower():
            l+=1
    return [l,u]
s=input("Enter a string: ")
ans=cnt(s)
print(f"Upper case = {ans[0]} and Lower case ={ans[1]}")
