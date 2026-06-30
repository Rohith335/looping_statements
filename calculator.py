# 12. Create a simple calculator using two numbers and an operator (+, -, *, /). 
A=int(input("enter a number:"))
B=int(input("enter a number:"))
c=input("enter operator:")
if c=='+':
    print("Addition:",A+B)
if c=='-':
    print("Subtarction:",A-B)
if c=='/':
    print("Division:",A/B)
if c=='*':
    print("Multiplication",A*B)
else:
    print("invalid operator")