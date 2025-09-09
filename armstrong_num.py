# 16. Write a Python program to check if a number is an Armstrong number.

# 153 -> (1)**3 + (5)**3 + (3)**3 =153 is armstrong number

def is_armstrong(num):
    length = len(str(num))

    total = 0 
    for i in str(num):
       total = total + int(i)**length

    return num == total   

answer = is_armstrong(153)       
print(answer)