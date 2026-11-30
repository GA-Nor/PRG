"""
Write a Python program that adds 3 numbers.

Create a function called `add_numbers()` that takes 3 numbers as parameters, and returns their sum.
Call the function with 3 numbers, and print each of the given numbers and the sum.
Calling the function with no numbers should return some default values, and the sum (sum=3 in this case)

"""

def add_numbers(first=1, second=1, third=1):
    return first + second + third


first = 5
second = 10
third = 15
sum = add_numbers(first, second, third)

print("First number: ", first)
print("Second number: ", second)
print("Third number: ", third)
print("Sum: ", sum)
