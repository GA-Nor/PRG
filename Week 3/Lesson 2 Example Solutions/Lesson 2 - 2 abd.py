"""
PRICE HELPERS
 
This program applies a 20% sale discount and adds 25% sales tax to a list of
prices. Each step is written as a small function.
 
TASK:
Convert apply_discount() and add_tax() into lambda functions.
Keep the program's output the same.
 
# normal fuction
def apply_discount(price):
    return price * 0.80
 
# normal fuction
def add_tax(price):
    return price * 1.25
 
 
prices = [10.00, 25.00, 40.00]
 
discounted = list(map(apply_discount, prices))
final_prices = list(map(add_tax, discounted))
 
print("Discounted:", discounted)
print("Final prices:", final_prices)
 
#convert fuctions into lambda expressions / lambada equivalet
apply_discount = lambda price: price * 0.80
add_tax = lambda price: price * 1.25
 
prices = [10.00, 25.00, 40.00]
#
discounted = list(map(apply_discount, prices))
final_prices = list(map(add_tax, discounted))
 
print("discounted:", discounted)
print("filnal prices:", final_prices)
 
 
TEMPERATURE CONVERTER
 
This program converts a list of Celsius temperatures to Fahrenheit using a
loop and a list.
 
TASK:
Refactor the loop to use map() with a lambda function.
Keep the program's output the same.
"""
 
# Original code using a loop:
celsius_temps = [0, 10, 25, 37]
 
fahrenheit_temps = []
for temp in celsius_temps:
    fahrenheit_temps.append(temp * 9 / 5 + 32)
 
print("Celsius:", celsius_temps)
print("Fahrenheit:", fahrenheit_temps)
 
# New code using map() and lambda
 
celsius_temps = [0, 10, 25, 37]
 
fahrenheit_temps = list(map(lambda temp: temp * 9 / 5 + 32, celsius_temps))
 
print("Celsius:", celsius_temps)
print("Fahrenheit:", fahrenheit_temps)
 
 