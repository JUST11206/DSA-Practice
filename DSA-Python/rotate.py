

def rotate(arr):
    for i in range(len(arr)-1):
        arr[i] ,arr[i+1] = arr[i+1],arr[i]
    return arr



arr = [1,2, 3, 4, 5] # [2,3,4,5,1]

#print(rotate(arr))

#left rotate

def l_rotate(arr,k):
    if len(arr) == 0:
        return arr
    k = k % len(arr) #handle rotation 
    for i in range(k):
        for j in range(len(arr)-1):
            arr[j], arr[j+1] = arr[j+1],arr[j]
    return arr
arr = [1,2, 3, 4, 5]
k = 8

# print(l_rotate(arr,k))

#linear search 
def search(arr,target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


arr = [10, 25, 30, 45, 50]
target = 30
print(search(arr,target))