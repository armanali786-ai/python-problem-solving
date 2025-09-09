# 37. Write a Python program to find the sum of elements in a list.
# import math

my_list = [1,2,3,6,7,8,92,3,4,5,6,7]
print(sum(my_list))

def sum_list(list1):
    sum = 0
    for i in list1:
        sum += i

    return sum

print(sum_list(my_list))    
