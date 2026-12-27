

def rotate(arr):
    for i in range(len(arr)-1):
        arr[i] ,arr[i+1] = arr[i+1],arr[i]
    return arr



arr = [1,2, 3, 4, 5] # [2,3,4,5,1]

print(rotate(arr))
