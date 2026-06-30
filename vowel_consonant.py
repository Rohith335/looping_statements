# 07. Check whether a character is a vowel or consonant. 
n=str(input("enter the value:"))
if n in 'aeiouAEIOU':   #or we can use list ['a','e','i','o','u']
    print('vowel')
else:
    print('consonant')
