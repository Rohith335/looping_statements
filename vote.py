# 03. Check whether a person is eligible to vote (age ≥ 18). 
A=int(input("Enter the age: "))
if A>=18:
    print("He is eligible for the vote")
else:
    print("He is not eligible for the vote")
if A>=60:
    print("He is a senior citizen")