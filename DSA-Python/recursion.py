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
print(fact(3)) #output is 0