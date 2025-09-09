# 26. Write a Python program to count vowels and consonants in a string.

def count_char(word):
    vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
    count_vowels=0
    count_consonants  = 0 
    for char in word:
        if char.isalpha(): 
            if char in vowels:
                count_vowels += 1
            else:
                count_consonants+=1

    return f"vowels = {count_vowels} and consonants = {count_consonants}"

result = count_char("arman ali kasambhaimir")
print(result)            


