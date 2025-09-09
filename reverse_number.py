# 24. Write a Python program to reverse a number.

# def reverse_number(num):
#     list1=[]
#     str1 = str(num)
#     for i in str1:
#         list1.append(i)
#     list2 = list1[::-1]

#     str2 = "".join(list2)

#     return int(str2)

# number = reverse_number(567)
# print(number)        


# second method
num = "5678"

rev = num[::-1]
print(rev)