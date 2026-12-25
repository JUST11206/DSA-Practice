#This is a Array 1D

arr = [1,2,3,4]
#traversal 1D array

for i in arr:
    print(i)

#insertion 
#use append() for the last
#use insert for specific pos
arr.append(5)
print("After Insertion")
for i in arr:
    print(i)

#pop() for delete last element 
arr.pop()
arr.pop()
print ("AFter Deletion")
for i in arr:
    print(i)

#searching 1D array 
#use enumerate() for the searching 
#its return 2 things , index and value

#Linear search
target = 20
for i, val in enumerate(arr):

    if(val == target):
        print("Target found :",i)

#binary search

low = 0
high = len(arr)-1
target = 2
i = 0
while(i<len(arr)):
    mid = int(low + (high-low)//2)
    if(target == arr[mid]):
        print(f"Target found at { mid} ")
        break
    elif(arr[mid] > target):
        high = mid-1
    else:
        low = mid+1             

#Mergiing array
#We use extend() to merge them 
#it return b in a it does not create new list 
#we also can create a new list 

#unsorted 
a = [1,12,3,4]
b = [5,62,7,8]

c= a+b   #Using create new list and copy a and b 
print(c)

a.extend(b) #using extend() it saves memory did not create copy of list 
print(a)

#sorted array merged

a = [1, 4, 7]
b = [2, 3, 6, 8]
i = 0 #index of a 
j = 0 #index of b

merged = []

while(i<len(a) and j<len(b)):
    if(a[i] <= b[j]):
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1

merged.extend(a[i:])
merged.extend(b[j:])
print("sorted merged")
print(merged)