'''13.	Take a number and print:
“FizzBuzz” (divisible by 3 & 5),
“Fizz” (only 3),
“Buzz” (only 5),
otherwise print number.'''

A= int(input("Enter a number: "))
if A%3==0 and A%5==0:
    print("FizzBuzz")
elif A%3==0:
    print("Fizz")
elif A%5==0:
    print("Buzz")
else:
    print("Not divisible")