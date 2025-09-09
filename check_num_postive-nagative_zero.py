# 9. Write a Python program to check if a number is positive, negative, or zero.

def check_number(num):

    if num > 0:
        return f"{num} is positive"

    elif num == 0:
        return f"{num} is Zero."

    else:
        return f"{num} is nagative."  

num  = int(input("enter number : "))
result = check_number(num)
print(result)