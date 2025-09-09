# 30. Write a Python program to count the frequency of characters in a string.



s = "aaaadddd vvvrty hhhhb"
freq = {}
for char in s:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1 

print(freq)           