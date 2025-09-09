# 38. Write a Python program to find the maximum and minimum elements in a list.

my_list = [1,2,3,4,5,6]
print("minimum number :",min(my_list))
print("maximum number :",max(my_list)) 

my_list.sort()
print("minimum number :",my_list[0])
print("maximum number :",my_list[-1])