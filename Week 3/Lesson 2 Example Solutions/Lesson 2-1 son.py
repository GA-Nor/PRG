def apply_discount(price):
    return price * 0.80


def add_tax(price):
    return price * 1.25


prices = [10.00, 25.00, 40.00]

discounted = list(map(apply_discount, prices))
final_prices = list(map(add_tax, discounted))

print("Discounted:", discounted)
print("Final prices:", final_prices)

apply_discount = lambda price: price * 0.80
add_tax = lambda price: price * 1.25

discounted_lambda = list(map(apply_discount, prices))
final_prices_lambda = list(map(add_tax, discounted_lambda))

print("Discounted (lambda):", discounted_lambda)
print("Final prices (lambda):", final_prices_lambda)