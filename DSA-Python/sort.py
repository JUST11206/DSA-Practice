def is_sorted(arr):
    for i in range(len(arr)-1):
        if arr[i] > arr[i+1]:
            return False

    return True
print(is_sorted([1, 2, 5, 4, 5]))  # True
print(is_sorted([1, 3, 2, 4, 5]))  # False

#Bubble sort
def sorted(arr):
    for i in range(len(arr)-1):
        for j in range(len(arr)-1):
            if arr[j] > arr[j+1]:

                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr
                
print(sorted([1, 3, 2, 4, 5])) 
print(sorted([1, -3, 2, -4, 5])) 
print(is_sorted([-4, -3, 1, 2, 5])) #True

#removes duplicates from zero

def removes_zero(arr):
    zero = []
    nums = []
    for i in range(len(arr)):
        if arr[i] == 0:
            zero.append(arr[i])
        elif arr[i] != 0:
            nums.append(arr[i])
    return nums+zero

print(removes_zero([1, 0, 0, 4, 2]))
print(removes_zero([0, 1, 0, 3, 12]))