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
