# 27. Write a Python program to check if a string is a palindrome.

def palindrome(str1):

    if str1 == str1[::-1]:
        return f"{str1} is palindrome."
    else:
        return f"{str1} is not palindrome."
    
check = palindrome("mom")
print(check)    