arr=[1,2,3,4,5,6,7,8,9]
ans=[]
def even(arr):
    for i in arr:
        if i%2==0:
            ans.append(i)
    return ans

print(f"Even numbers in given list are:{even(arr)}")
