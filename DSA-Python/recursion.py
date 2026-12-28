#count 
def done(count):
    if count == 2:
        return
    print(count)
    count -= 1
    done(count)

#done(5)

#hello world

def hello(n):
    if n == 0:
        return
    print("Hello World!")
    hello(n-1)

#hello(5)

def hello(i,n):
    if i > n:
        return
    print(i,"Hello world!")
    hello(i+1,n)

#hello(1,7)

def submission(i,sum):
    if i<1:
        return sum
    return submission(i-1,sum+i)

res = submission(5,0)
# print(res)

def fact(n):
    if n==0:
        return 0
    return fact(n-1)
# print(fact(3)) #output is 0

#reverse array using recursion



def reverse(arr):
    low = 0
    high = len(arr)-1
    while low < high:
        arr[low] ,arr[high] = arr[high],arr[low]
        low += 1
        high -= 1
    return arr

arr = [1,2,3,4,5]
print(reverse(arr)) #none ?


arr = [1,2,3,4,5]
def revers(arr,i,j):
    if i>=j:
        return arr
    arr[i],arr[j] = arr[j],arr[i]
    return revers(arr,i+1,j-1)

print(revers(arr,0,4))

    
