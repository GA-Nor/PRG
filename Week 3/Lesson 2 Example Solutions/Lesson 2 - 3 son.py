def convert_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def describe_temperature(celsius):
    if celsius < 10:
        return "Cold"
    elif celsius <= 25:
        return "Mild"
    else:
        return "Warm"


def show_weather_report(celsius):
    desc_temp = lambda celsius: "Cold" if celsius < 10 else "Mild" if celsius <= 25 else "Warm"
    fahrenheit = convert_to_fahrenheit(celsius)
    description = describe_temperature(celsius)
    print(f"{celsius} C is {fahrenheit:.1f} F")
    print(f"Description: {description}")
    print(desc_temp(celsius))

try:
    temperature = float(input("Enter the temperature in Celsius: "))
    show_weather_report(temperature)
except ValueError:
    print("Please enter a valid number.")