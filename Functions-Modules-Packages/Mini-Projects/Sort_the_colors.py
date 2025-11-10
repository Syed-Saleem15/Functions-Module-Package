color = input("Enter colors separated by hyphen: ")
def sort(arr):
    ans = arr.split('-')
    return "-".join(sorted(ans))
print(f"The final list is {sort(color)}")

