# 32. Write a Python program to find the power of a number using recursion.


def power_num(num,p):

    if p==0:
        return 1
    else:
        return num*(power_num(num,p-1))
    
result = power_num(4,3)
print(result)    





