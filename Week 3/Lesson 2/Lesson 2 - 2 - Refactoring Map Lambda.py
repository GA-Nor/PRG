"""
TEMPERATURE CONVERTER

This program converts a list of Celsius temperatures to Fahrenheit using a
loop and a list.

TASK:
Refactor the loop to use map() with a lambda function.
Keep the program's output the same.
"""

celsius_temps = [0, 10, 25, 37]

fahrenheit_temps = []
for temp in celsius_temps:
    fahrenheit_temps.append(temp * 9 / 5 + 32)

print("Celsius:", celsius_temps)
print("Fahrenheit:", fahrenheit_temps)
