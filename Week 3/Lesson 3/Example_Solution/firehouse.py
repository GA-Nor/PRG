"""Part 2: Firehouse script solution."""

from firefighter import Firefighter

ff1 = Firefighter("Alex", "Brown", 1001, 34)
ff2 = Firefighter("Sam", "Green", 1002, 28)
ff3 = Firefighter("Jo", "White", 1003, 41)

print(f"{ff1.name} {ff1.surname}, staff no. {ff1.staff_number}, age {ff1.age}")
print(f"{ff2.name} {ff2.surname}, staff no. {ff2.staff_number}, age {ff2.age}")
print(f"{ff3.name} {ff3.surname}, staff no. {ff3.staff_number}, age {ff3.age}")
print("Total firefighters:", Firefighter.count)
