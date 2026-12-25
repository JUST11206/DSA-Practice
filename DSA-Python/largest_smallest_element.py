#find the largest element
arr = [5,2,9,11,7]

max = arr[0]
for i in range(len(arr)):
    if arr[i] > max:
        max = arr[i]
    
#print(max)
"""
take a max var init with nums[o]
then compare the every element throught the iteration
if max > arr[i]:
    max = arr[i]
return max    
"""

#now make the func

def find_largest(arr):
    max = arr[0]
    for i in range(len(arr)):
        if arr[i] > max:
            max = arr[i]
    return max

# nums = [1,2,3,4]
# res = find_largest(nums)
# print(res)
 
#find the second largest distinct elemsnts
# arr = [10, 5, 20, 8, 20,17, 15]  #output -- > 15  not the 20 bcz its distinct element or unique

# larg = arr[0]
# sec_larg = -1

# for i in range(len(arr)):
#     if larg < arr[i]:
#         sec_larg = larg
#         larg = arr[i]
#     elif larg > arr[i] and arr[i] > sec_larg:
#         sec_larg = arr[i]
    
# print(sec_larg)

"""
WE use take same method use variable to store two value 
largest = arr[0]
second largest = -1

then compare every iteration
 if arr[i] > large:
            second_large = large
            large = arr[i]

 elif arr[i] < large and arr[i] > second_large:
    second_large = arr[i]

print(second_large)
"""
#func for second_largest

def second_largest(arr):
    large = arr[0]
    second_large = -1
    for i in range(len(arr)):
        if arr[i] > large:
            second_large = large
            large = arr[i]
        elif arr[i] < large and arr[i] > second_large:
            second_large = arr[i]
    return second_large

# arr = [1, 5, 20, 9, 5]
# res = second_largest(arr)
# print(res)

#find smallest element

# arr = [11,-2,3,45,5]

# min = arr[0]
# for i in range(len(arr)):
#     if arr[i] < min:
#         min = arr[i]

# #print(min)

#func for minimum

def minimum(arr):
    min = arr[0]
    for i in range(len(arr)):
        if arr[i] < min:
            min = arr[i]
    return min

# arr = [3,2,-4,1,-2]
# res = minimum(arr)
# print(res)

# arr = [2,5,11,15,20]
# smallest = arr[0]
# second_smallest = -1
# for i in range(len(arr)):
#     if arr[i] < smallest:
#         second_smallest = smallest
#         smallest = arr[i]
#     elif arr[i] > smallest and arr[i] < second_smallest:
#         second_smallest = arr[i]
#print(second_smallest)

def second_smallest(arr):
    smallest = arr[0]
    second_smallest = None
    
    for i in range(len(arr)):
        if arr[i] < smallest:
            second_smallest = smallest
            smallest = arr[i]
        elif arr[i] > smallest and (second_smallest is None or arr[i] < second_smallest):
            second_smallest = arr[i]
    return second_smallest

# arr = [3, 2, -4, 1, -2]
# res = second_smallest(arr)
# print(res)
