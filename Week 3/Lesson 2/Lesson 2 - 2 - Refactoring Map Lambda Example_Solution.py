"""Refactored solution for the Temperature Converter task."""

celsius_temps = [0, 10, 25, 37]

fahrenheit_temps = list(map(lambda temp: temp * 9 / 5 + 32, celsius_temps))

print("Celsius:", celsius_temps)
print("Fahrenheit:", fahrenheit_temps)
