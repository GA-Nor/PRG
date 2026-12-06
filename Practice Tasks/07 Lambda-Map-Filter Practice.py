"""
LAMBDA, MAP AND FILTER PRACTICE: 30 TASKS

Write a separate program for each task. Use the specified tool in every
task: write a lambda expression for tasks 01-10, map() for tasks 11-20,
and filter() for tasks 21-30. For map() and filter(), you may pass either
a lambda expression or a named function, as each task allows.

The four spaces before each example line only indent it here; do not print
them. For list results, convert map() or filter() to list() so the values
are displayed.

============================================================
QUICK GUIDE
============================================================
ITERABLE - An iterable is any Python object capable of returning 
           its members one at a time, such as a list, tuple, or string.


LAMBDA
    A lambda creates a small, unnamed function containing one expression.
    The expression's value is returned automatically.

    Syntax:
        lambda parameter: expression

    Example:
        square = lambda number: number * number
        print(square(4))

    A lambda can take more than one parameter:
        add = lambda first, second: first + second

    Common use case: a short operation needed in one place, such as a
    calculation or a custom sort key. Use a regular def function when the
    logic needs multiple statements or a descriptive reusable name.

MAP
    map() applies a function to every item in an iterable (list, tuple, string) and returns an
    iterator of the results. Use list() to collect and display the results.

    Syntax:
        list(map(function, iterable))

    Example:
        numbers = [1, 2, 3]
        doubled = list(map(lambda number: number * 2, numbers))

    Common use case: transform every item, such as converting all names to
    uppercase or converting a list of temperatures.

FILTER
    filter() tests each item with a function and keeps the original items
    for which the function returns True. It returns an iterator; use list()
    to collect and display the results.

    Syntax:
        list(filter(condition_function, iterable))

    Example:
        numbers = [1, 2, 3, 4]
        evens = list(filter(lambda number: number % 2 == 0, numbers))

    Common use case: select matching items, such as keeping only passing
    scores or products with low stock.

============================================================
LAMBDA TASKS - EASY
============================================================

01. SQUARE A NUMBER
    Create a lambda that returns a number multiplied by itself. Store it
    in a variable, then call it with 4 and 7.

    Expected terminal output:
    16
    49

02. MULTIPLY TWO VALUES
    Create a lambda with two parameters that returns their product. Call it
    with 3 and 5.

    Expected terminal output:
    15

03. ADD THREE NUMBERS
    Create a lambda that takes three numbers and returns their sum. Call it
    with 2, 4 and 6.

    Expected terminal output:
    12

04. RETURN THE LARGER NUMBER
    Create a two-parameter lambda that returns the larger value using a
    conditional expression. Test it with (8, 3) and (2, 9).

    Expected terminal output:
    8
    9

05. GREET A PERSON
    Create a lambda that takes a name and returns "Hello, " followed by the
    name and an exclamation mark. Call it with "Ana" and print the result.

    Expected terminal output:
    Hello, Ana!

06. CELSIUS TO FAHRENHEIT
    Create a lambda that converts Celsius to Fahrenheit using
    (celsius * 9 / 5) + 32. Call it with 0 and 20.

    Expected terminal output:
    32.0
    68.0

07. CHECK FOR EVEN
    Create a lambda that returns True when its number is even and False
    otherwise. Test it with 4 and 7.

    Expected terminal output:
    True
    False

08. SORT PAIRS BY NUMBER
    Given pairs = [("pen", 3), ("paper", 1), ("tape", 2)], use sorted()
    with a lambda key to sort the pairs by their number, smallest first.

    Expected terminal output:
    [('paper', 1), ('tape', 2), ('pen', 3)]

09. SORT NAMES BY LENGTH
    Use sorted() and a lambda key to sort ["Alexander", "Bo", "Kim"] from
    shortest name to longest name.

    Expected terminal output:
    ['Bo', 'Kim', 'Alexander']

10. UPPERCASE A WORD
    Call a lambda directly, without first assigning it to a variable, to
    convert "python" to uppercase. Print the result.

    Expected terminal output:
    PYTHON

============================================================
MAP TASKS - EASY
============================================================

11. DOUBLE EACH NUMBER
    Use map() with a lambda to double every number in [1, 2, 3, 4].

    Expected terminal output:
    [2, 4, 6, 8]

12. UPPERCASE WORDS
    Use map() to convert ["pen", "paper", "tape"] to uppercase. Use either
    a lambda or a named function.

    Expected terminal output:
    ['PEN', 'PAPER', 'TAPE']

13. COUNT CHARACTERS
    Use map() to get the length of every word in ["cat", "horse", "ox"].
    Use either a lambda or a named function.

    Expected terminal output:
    [3, 5, 2]

14. ADD TAX TO PRICES
    Use map() to add 25% tax to each price in [10, 20, 40]. Use either a
    lambda or a named function, and round each result to two decimal places.

    Expected terminal output:
    [12.5, 25.0, 50.0]

15. CLEAN NAMES
    Use map() to strip surrounding whitespace and title-case each value in
    ["  ana ", "BO", " kim"]. Use either a lambda or a named function.

    Expected terminal output:
    ['Ana', 'Bo', 'Kim']

16. SQUARE EACH NUMBER
    Write a named function called square_number() that returns the square
    of its argument. Use map() with that function on [2, 3, 4].

    Expected terminal output:
    [4, 9, 16]

17. CELSIUS TEMPERATURES
    Use map() to convert [0, 10, 25] degrees Celsius to Fahrenheit. Use
    either a lambda or a named function. Round to one decimal place.

    Expected terminal output:
    [32.0, 50.0, 77.0]

18. FORMAT SCORES
    Use map() to turn each number in [7, 9, 10] into a string beginning
    with "Score: ". Use either a lambda or a named function.

    Expected terminal output:
    ['Score: 7', 'Score: 9', 'Score: 10']

19. GET PRODUCT NAMES
    Given products = [("pen", 5), ("paper", 12), ("tape", 3)], use map()
    to create a list containing only the product names. Use either a lambda
    or a named function.

    Expected terminal output:
    ['pen', 'paper', 'tape']

20. CONVERT MINUTES TO SECONDS
    Use map() to convert [1, 2, 5] minutes to seconds. Use either a lambda
    or a named function.

    Expected terminal output:
    [60, 120, 300]

============================================================
FILTER TASKS - EASY
============================================================

21. KEEP EVEN NUMBERS
    Use filter() with a lambda or named function to keep only even numbers
    from [1, 2, 3, 4, 5, 6].

    Expected terminal output:
    [2, 4, 6]

22. KEEP NUMBERS ABOVE FIVE
    Use filter() to keep numbers greater than 5 from [2, 8, 5, 9]. Use
    either a lambda or a named function.

    Expected terminal output:
    [8, 9]

23. KEEP LONG WORDS
    Use filter() to keep words longer than three characters from
    ["cat", "horse", "dog", "bird"]. Use either a lambda or a named function.

    Expected terminal output:
    ['horse', 'bird']

24. REMOVE BLANK TEXT
    Use filter() to keep only strings that are not empty after stripping
    whitespace from ["pen", "", "  ", "tape"]. The original strings should
    be kept in the result. Use either a lambda or a named function.

    Expected terminal output:
    ['pen', 'tape']

25. KEEP NAMES STARTING WITH K
    Use filter() to keep names that start with uppercase "K" from
    ["Kim", "ana", "Kai", "Bo"]. Match case exactly.

    Expected terminal output:
    ['Kim', 'Kai']

26. KEEP POSITIVE NUMBERS
    Write a named function called is_positive() that returns True when its
    number is greater than 0. Use filter() with it on [-2, 0, 3, 5].

    Expected terminal output:
    [3, 5]

27. KEEP IN-STOCK PRODUCTS
    Given stock = [("pen", 3), ("paper", 0), ("tape", 2)], use filter() to
    keep tuples whose quantity is greater than 0. Use either a lambda or a
    named function.

    Expected terminal output:
    [('pen', 3), ('tape', 2)]

28. KEEP PASSING SCORES
    Use filter() to keep scores of at least 50 (the passing mark) from
    [35, 50, 72, 49]. Use either a lambda or a named function.

    Expected terminal output:
    [50, 72]

29. KEEP AFFORDABLE ITEMS
    Given products = [("pen", 5), ("book", 20), ("tape", 3)], use filter()
    to keep products priced below 10. Use either a lambda or a named function.

    Expected terminal output:
    [('pen', 5), ('tape', 3)]

30. FILTER WITH TWO CONDITIONS
    Given stock = [("pen", 3), ("paper", 5), ("tape", 2), ("book", 0)],
    use filter() to keep products with a quantity of at least 3 and a name
    that is not "paper". Use either a lambda or a named function.

    Expected terminal output:
    [('pen', 3)]
"""
