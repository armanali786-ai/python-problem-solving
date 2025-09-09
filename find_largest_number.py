# 12. Write a Python program to find the largest among three numbers.

def largest_number(a,b,c):

    if a>b and a>c:
        return f"{a} is grater"
    
    elif b>a and b>c:
        return f"{b} is grater"
    
    else:
        return f"{c} is grater"
    
print(largest_number(60,39,37))    