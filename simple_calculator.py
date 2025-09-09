# 33. Write a Python program to implement a simple calculator.

def calculator(num1,op,num2):
    if op == "+":
        return num1+num2
    elif op == "-":
        return num1-num2
    elif op == "*":
        return num1*num2
    else:
        return num1/num2
    
num1 = float(input("enter num1 :")) 
op = input("enter operator(+,-,*,/) :")
num2 = float(input("enter num2 :"))   

operation = calculator(num1,op,num2)
print(num1,op,num2,"=",operation)