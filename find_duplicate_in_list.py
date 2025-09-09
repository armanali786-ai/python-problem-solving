# 34. Write a Python program to find duplicates in a list.


def find_duplicate(list1):
    set1 = set(list1)
    duplicate =[]
    for element in list1:
        if list1.count(element) > 1 and element not in duplicate:
            duplicate.append(element)
        

    return duplicate        




list1 = [1,1,2,3,4,5,5,6,6,6,6,6]
duplicate_elements = find_duplicate(list1)
print("duplicate elements are :",duplicate_elements)
