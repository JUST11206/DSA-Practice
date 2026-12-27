

def rotate(arr):
    for i in range(len(arr)-1):
        arr[i] ,arr[i+1] = arr[i+1],arr[i]
    return arr



arr = [1,2, 3, 4, 5] # [2,3,4,5,1]

#print(rotate(arr))

#left rotate
arr = [1,2, 3, 4, 5]
k = 2

def l_rotate(arr):
    for i in range(k):
        for j in range(len(arr)-1):
            arr[j], arr[j+1] = arr[j+1],arr[j]
    return arr

print(l_rotate(arr))