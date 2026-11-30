"""
Write a Python program that adds 3 numbers.

Create a function called `add_numbers()` that takes 3 numbers as parameters, and returns their sum.
Call the function with 3 numbers, and print each of the given numbers, and the sum
Calling the function with no numbers should return some default values, and the sum

"""

def add_numbers(num1 = 1, num2 = 1, num3 = 1):
    total = num1 + num2 + num3
    print("Sum: ", total)
    print("Num 1: ", num1)
    print("Num 2: ", num2)
    print("Num 3: ", num3)

add_numbers(5,6,8)