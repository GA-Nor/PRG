"""
Time Limit - 20 min

Write a program that passes a list of numbers through three functions. Each
function must pass its result to the next function.

FUNCTION 1: MULTIPLY AND FIND THE SQUARE ROOT 
- Create a function that accepts a non-empty list of positive numbers.
- Multiply all numbers in the list together.
- Return the square root of the product.

FUNCTION 2: BUILD A NUMBER SEQUENCE
- Create a function that accepts the number returned by Function 1 and a sequence length.
- The sequence length must be 4, 5, or 6.
- Create each following value by doubling the previous value and adding 1.
- Return the completed list.

FUNCTION 3: SUM, REVERSE, AND PRINT
- Create a function that accepts the generated list and the starting number.
- Calculate the sum of the numbers in the list.
- Reverse the digits in the number
- Print the result in this format:
  Your number {n} results in {x}


Call the three functions in order, passing each result to the next function.

EXAMPLE
For the input list [2, 8], the product is 16 and its square root is 4.0.
With a sequence length of 4, the generated list is:
[4.0, 9.0, 19.0, 39.0]

The sum is 71.0. Reversing its string representation gives 0.17, so the
printed line is:
Your number 4.0 results in 0.17

YOUR CODE
"""
