arr=[8,2,3,0,7]
def add_list(arr):
    s=0
    for i in arr:
        s+=i
    return s
print(f'Sum={add_list(arr)}')
