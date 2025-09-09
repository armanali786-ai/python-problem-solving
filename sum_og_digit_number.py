# 23. Write a Python program to find the sum of digits of a number.



def sum_digit(n):
    sum = 0
    n = str(n)
    for digit in n:
        sum += int(digit)
    return sum     
    

sum = sum_digit(999)
print(sum)