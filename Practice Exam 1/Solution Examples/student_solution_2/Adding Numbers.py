"""
Write a Python program that adds 3 numbers.

Create a function called `add_numbers()` that takes 3 numbers as parameters, and returns their sum.
Call the function with 5 numbers, and print each of the given numbers, and the sum
Calling the function with no numbers should return some default values, and the sum

"""

def add_numbers(*numbers, default=0):
    if not numbers:
        print("Numbers missing in function inpput")
    total = 0
    for i in (numbers):
        try:
            total += i
        except TypeError:
            print(f"Value not vallid: {i}")
    print(f"The numbers are: {', '.join(str(number) for number in numbers)}")
    print(f"The sum is: {total}")
    return total

numbers = (10,20,30)
total = add_numbers(*numbers)

