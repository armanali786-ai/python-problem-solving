# 45. Write a Python program to iterate over dictionary items.

dict1 = {
    1 :"arman",
    2:"minhaj",
    3:"jishan",
    4:"tanvir"
}


for key in dict1.keys():
    print(key)

for value in dict1.values():
    print(value)


#for pairing
for key,value in dict1.items():
    print(f"key = {key} and  value = {value}")

for item in dict1.items():
    print(item)    