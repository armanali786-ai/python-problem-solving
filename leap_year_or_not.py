# 11. Write a Python program to check if a year is a leap year.

def leap_year_or_not(year):

    if year % 4 == 0:
        return "leap year"
    else:
        return "not a leap year"
    
print(leap_year_or_not(2025))    