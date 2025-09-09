# 49. Write a Python program to create a set and perform basic operations.

set1 = {"arman","jishan",1,True}
set2 ={"arman","minhaj"}

set1.add(6)
print(set1)

set1.remove(6)
print(set1)

set3 = set1.union(set2)
print("union = ",set3)

set4 = set1.intersection(set2)
print("intersection = ",set4)

print(True in set1)

