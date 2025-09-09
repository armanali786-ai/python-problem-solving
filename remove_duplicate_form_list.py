# 35.Write a Python program to remove duplicates from a list.

# list1 =[1,1,1,2,3,4,55,5,5,6,6,6]

# set1 = set(list1)
# print(list(set1))


#2nd method:

def remove_duplicates(list1):

    new_list = []
    for item in list1:
        if item not in new_list:
            new_list.append(item)
    return new_list


numbers = [0,0,0,2,2,2,3,3,3,34,4,]
without_duplicate = remove_duplicates(numbers)     
print(without_duplicate)   