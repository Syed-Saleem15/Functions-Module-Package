s = '123abc'
def reverse(s):
    s=list(s)
    i=0
    j =len(s)-1
    while i < j:
        s[i],s[j]=s[j],s[i]
        j-=1
        i+=1
    return ''.join(s)

print(f"Reverse string is {reverse(s)}")
