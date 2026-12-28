#binary search

def search(arr,target):
    low = arr[0]
    high = len(arr)-1
    

    for i in range(len(arr)):
        mid = low + (high-low)//2
        if mid < target:
            low = mid+1
        elif mid > target:
            high = mid-1
        else:
            return i



target = 2
arr = [3,2,1,4]
print(search(arr,target))