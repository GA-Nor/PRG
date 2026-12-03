"""
FIREFIGHTER AND FIREHOUSE

PART 1: FIREFIGHTER CLASS
1. Create a module file called firefighter.py. (Already created)
2. In it, create a class called Firefighter with:
   - the attributes name, surname, staff_number and age
   - a class attribute count that tracks the number of firefighters
3. Initialise all instance attributes in the constructor (__init__).
4. Increase count by 1 in the constructor.

PART 2: FIREHOUSE SCRIPT - This one
1. Create a script called firehouse.py.
2. Import Firefighter from the firefighter module. (from Firefighter import firefighter)
3. Create at least three different firefighters.
4. Display each firefighter's name, surname, staff number and age.
5. Display the total number created using Firefighter.count.

HINTS:
- Instance attributes use self (self.name = name).
- Set count = 0 inside the class, above __init__, and increment it using
  Firefighter.count.
- Use from firefighter import Firefighter in firehouse.py.

EXAMPLE OUTPUT:
Alex Brown, staff no. 1001, age 34
Sam Green, staff no. 1002, age 28
Jo White, staff no. 1003, age 41
Total firefighters: 3
"""
