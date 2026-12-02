"""
lambda, map(), and filter()

lambda creates a small, unnamed function, sometimes called inline functions.
map() applies a function to every item.
filter() keeps items that pass a condition.

map() and filter() return iterators, so use list() to display all results.
"""



"""
--------- Lambda -----------
Useful when you only need to use 1 expression (produce a value)
And only need to use the function once

Examples:
Calculate a number
Convert a string to lowercase/uppercase

Not used with statements such as:
print("This is a sentence")

x = 5 (assignment statement)

Multiple statements
if x = 5:
    print(x)
    return x
"""


# Instead of the following function: 
def square_number(number):
    return number * number

# We can use a lambda function that squares one number
square  =  lambda number: number * number
print("Square of 4 using lambda:", square(4))
print("Square of 4 using function: ", square_number(4))


# lambda - creates the function
# number: - the input parameter, : separates the input parameter from the calculation
# number * number - The calculation
# We store this function in the variable "square"
# Then we call it like a function: square(4)


# We can also pass multiple variables, so instead of:
def add_numbers(a,b,c):
    return a+b+c

# We can create a lambda function that calculates this, and store it in a variable
add = lambda a,b,c: a+b+c
print("Adding 4,5,6 using lambda = ", add(4,5,6))

# We can also make decisions:
largest_number = lambda a,b: a if a >= b else b
print("Largest number of 4 and 6, ",largest_number(4,6))

# Instead of:
def largestNumber(a,b):
    if(a >= b):
        return a
    else:
        return b






#-------- Map ---------
#When you want to apply a function (regular or lambda (inline)) to a list
#Doing *something* to all the items in the list

numbers = [1, 2, 3, 4, 5, 6]

# map: Goes through each of the numbers in the list
# and squares every number in the list, returning a list

#result             --------function------------,  list
squares = list(map(lambda number: number * number, numbers))
print("Lambda and Map to square numbers:", squares)

# We can also combine it with a function:
def square_n(n):
    result = n*n
    return result

#result            function, list
squares = list(map(square_n, numbers))
#Important, we call the function by name, without ()!
print("Function and Map to square numbers: ", squares)

#Alternative, exactly the same as the above:
new_list = []

for n in numbers:
    r = n*n
    new_list.append(r)








#------- Filter ------
#Only keep items in a list that match the expression (True or False)

numbers = [1, 2, 3, 4, 5, 6]

# filter: keep only numbers divisible by 2
# tests each condition, and for those that evaluate to True, is kept
# We return the end result as a list
#                          -------function---------------, list
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
print("Even numbers only, using Filter and Lambda:", even_numbers)


# We could also instead do this:
even_numbers = []
for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)
print("Even numbers using a regular For-loop:", even_numbers)


#This can also be used with a regular function
def is_even(n):
    return n % 2 == 0

#                          function, list
even_numbers = list(filter(is_even, numbers))
print("Even numbers using a function:", even_numbers)




"""
----------- Modulus operator -------------
Great for finding odd / even numbers (and alot of other things)
Example:
1 % 2 == 0   # False
2 % 2 == 0   # True
3 % 2 == 0   # False
4 % 2 == 0   # True

% = Modulus operator = Gives the remainder after division.
8 % 2 = "How many groups of 2 can fit in 8, without going over?"
8 % 2 = 0

How about 13 % 5?
5 goes into 13 2 times (10) without going over, with 3 remainder.
13 % 5 = 3

"""