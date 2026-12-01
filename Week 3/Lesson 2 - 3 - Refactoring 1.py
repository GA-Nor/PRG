"""
WEATHER REPORT

This program asks for a temperature in Celsius, converts it to Fahrenheit,
and prints a simple description of the temperature.

The show_weather_report() function currently handles both the conversion
and the temperature description.

TASK:
Refactor show_weather_report() into two smaller functions:
1. convert_to_fahrenheit(celsius) returns the Fahrenheit temperature.
2. describe_temperature(celsius) returns "Cold", "Mild", or "Warm".

Update the program to call both functions and keep the output the same.

HINTS:
- Each new function should do one job only and use return, not print.
- Move the conversion line into convert_to_fahrenheit().
- Move the if/elif/else into describe_temperature().
- Keep the print statements in show_weather_report(), and have it call
  your two new functions to get the values it prints.
- Test with 5, 20 and 30 to check all three descriptions.
"""


def show_weather_report(celsius):
    fahrenheit = (celsius * 9 / 5) + 32

    if celsius < 10:
        description = "Cold"
    elif celsius <= 25:
        description = "Mild"
    else:
        description = "Warm"

    print(f"{celsius} C is {fahrenheit} F")
    print(f"Description: {description}")


temperature = float(input("Enter the temperature in Celsius: "))
show_weather_report(temperature)
