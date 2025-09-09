# 15. Write a Python program to print the Fibonacci sequence.

# def fibonacci(n):

#     a,b = 0,1
#     for i in range(n):

#         print(a,end=" ")

#         a,b = b ,a+b

# print(fibonacci(10))


def fib(n):

    if n<=1:
        return n

    else:
        return fib(n-1)+fib(n-2)
    
for i in range(10):

    print(fib(i))    


