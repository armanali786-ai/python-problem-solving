# 13. Write a Python program to find the factorial of a number.

# def fact(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n * fact(n-1)

# print(fact(10))



n=5
fact = 1
for i in range(1,n+1):
    fact *= i
print(fact)



