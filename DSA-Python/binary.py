#binary search

def search(arr,target):
    low = arr[0]
    high = len(arr)-1
    

    for i in range(len(arr)):
        mid = low + (high-low)//2
        if arr[mid] < target:
            low = mid+1
        elif arr[mid] > target:
            high = mid-1
        else:
            return mid
    return low

arr = [2, 4, 6, 8, 10]
target = 7
#print(search(arr,target))

#sqare root

def root(x):
    low = 0
    high = x
    ans = 0
    while low <= x:
        mid = low + (high - low)//2
        if mid * mid <= high:
            ans = mid
            low = mid+1
        else:
            high = mid-1
    return ans
            
print(root(4))
        
   
        