# 16. Find the largest of three numbers using nested if. 
A=int(input("Enter first number: "))
B=int(input("Enter second number: "))
C=int(input("Enter third number: "))
if A>B:
    if A>C:
        print(A, "is greater")
    else:
        print(C, "is greater")
else:
    if B>C:
        print(B, "is greater")
    else:
        print(C, "is greater")
