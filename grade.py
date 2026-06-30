# 11.	Take marks and print grade:
# A (90+), B (75–89), C (50–74), Fail (<50). 
A=int(input("Enter marks: "))
if A>90:
    print(A, "A Grade")
elif A>75:
    print(A, "B Grade")
elif A>50:
    print(A, "C Grade")
elif A<50:
    print(A, "Fail")