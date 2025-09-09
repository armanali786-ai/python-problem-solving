# 10.  Write a Python program to check if a number is odd or even.

def odd_or_even(num):

    if num % 2 == 0:
        return "even"
    else:
        return "odd"


num = int(input("enter number : "))
result = odd_or_even(num)    
print(result)