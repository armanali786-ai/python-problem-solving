# 42. Write a Python program to create a dictionary from two lists.

keys = [1,2,3]
values = ["arman","minhaj","jishan"]

my_dict={}

for i in range(len(keys)):
    my_dict[keys[i]]=values[i]

print(my_dict)
