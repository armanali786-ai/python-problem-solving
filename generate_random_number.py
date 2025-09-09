# 6. Write a Python program to generate a random number.

import random

num1 = random.randint(1,100)
print("generate random inetger",num1)

num2 = random.random()
print("generate randome float(0-1)",num2)

num3 = random.uniform(1,100)
print("generate  random float(1-100): ",num3)

numbers = [1,2,3,56,78,"arman",True,9.88]

choice = random.choice(numbers)
print(choice)

#random.randrange(from,to,steps)
num4 = random.randrange(0,100,5)
print("generate random int 1 to 100 5 step difference : ",num4)
