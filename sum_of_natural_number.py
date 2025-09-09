# 18. Write a Python program to find the sum of natural numbers up to n.

def sum_of_n(n):
    sum = n/2 * (n+1)

    return sum

sum = sum_of_n(100)
print(int(sum))