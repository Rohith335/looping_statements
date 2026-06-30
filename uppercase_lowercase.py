# 14. Check whether a character is uppercase, lowercase, digit, or special character. 
A= input("enetr the value:")
if A in 'abcdefghijklmnopqrstuvwxyz':
    print("lowercase")
elif A in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
    print("uppercase")
elif A in '0123456789':
    print("digit")
elif A in '!@#$%^&&*()_+':
    print("special character")