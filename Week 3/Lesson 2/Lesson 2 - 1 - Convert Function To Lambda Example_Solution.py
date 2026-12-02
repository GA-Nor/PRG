"""Refactored solution for the Price Helpers task."""

apply_discount = lambda price: price * 0.80
add_tax = lambda price: price * 1.25

prices = [10.00, 25.00, 40.00]

discounted = list(map(apply_discount, prices))
final_prices = list(map(add_tax, discounted))

print("Discounted:", discounted)
print("Final prices:", final_prices)
