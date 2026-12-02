celsius_temps = [0, 10, 25, 37]

fahrenheit_temps = []
for temp in celsius_temps:
    fahrenheit_temps.append(temp * 9 / 5 + 32)

print("Celsius:", celsius_temps)
print("Fahrenheit:", fahrenheit_temps)

fahrenheit_temps = list(map(lambda temp: temp * 9 / 5 + 32, celsius_temps))

print("Celsius (map and lambda):", celsius_temps)
print("Fahrenheit (map and lambda):", fahrenheit_temps)