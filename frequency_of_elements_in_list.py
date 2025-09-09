# 43. Write a Python program to count the frequency of elements in a list using a dictionary.

my_list = [1,2,2,2,2,2,2,2,2,2,2,2,2,2,3,4,4,4,5,5,5,5,56,6,6,6,6,6,6]

def freq(list1):
    my_dict={}
    for element in list1:
        if element in my_dict:
            my_dict[element] += 1
        else:
            my_dict[element] = 1 

    return my_dict

frequncy = freq(my_list)
print(frequncy)   