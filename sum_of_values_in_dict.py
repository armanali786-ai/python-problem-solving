# 48. Write a Python program to find the sum of values in a dictionary.

dict1 = {
    "arman" : 20,
    "jishan":20,
    "minhaj" : 27,
    "tanvie" : 14
}
total = 0
for value in dict1.values():
    total +=value
print(total)