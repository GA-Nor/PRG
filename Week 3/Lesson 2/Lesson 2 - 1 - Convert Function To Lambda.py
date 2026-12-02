"""
PRICE HELPERS

This program applies a 20% sale discount and adds 25% sales tax to a list of
prices. Each step is written as a small function.

TASK:
Convert apply_discount() and add_tax() into lambda functions.
Keep the program's output the same.
"""


def apply_discount(price):
    return price * 0.80


def add_tax(price):
    return price * 1.25


prices = [10.00, 25.00, 40.00]

discounted = list(map(apply_discount, prices))
final_prices = list(map(add_tax, discounted))

print("Discounted:", discounted)
print("Final prices:", final_prices)
