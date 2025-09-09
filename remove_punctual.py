# # 28. Write a Python program to remove punctuation from a string.

import string

str1 = "arman!!!@@@###hello< kem cho!!!$$$%%%%****"
result =""
for char in str1:
    if char not in  string.punctuation:
        result+=char

print(result)        




# print(string.punctuation)

