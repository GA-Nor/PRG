"""
Deconstruction problems using Pseudocode and Flowcharts

SIMPLE CAFE ORDER

The menu list stores each item as [name, price].

The program should:
1. Ask the user for a menu item and quantity.
2. Calculate the order total.
3. Apply a 10% discount if the total is $10 or more.
4. Print the result, or explain if the item is not on the menu.

Write pseudocode and draw a flowchart before writing the program.
"""

#index 0 in the outer list is ["coffee", 3.00], index 0 = "coffee", index 1 = 3.00
#[0][0] = Coffee
#[0][1] = 3.00
#[1][0] = Sandwich
#[1][1] = 6.00
menu = [
    ["Coffee", 3.00],
    ["Sandwich", 6.00],
    ["Cake", 4.00],
]


"""
Pseudocode:
START, CREATE, ASK, SET, FOR, IF, PRINT, FUNCTION

ask user for input: product and quanity:

    item = input(f"Enter order: ")
    quantity = int(input(f"Quantity: "))

Problem 1: how do we find the item? because we need the price for the specific item
    For each item in the list, check if the first element (the name) matches with the users item input
        if it does, get the price which is element 2 in the list

#We are checking if the item ordered by the user matches something we have on the menu
    if(item == menu[0][0]) #[0][0] means coffee
        price = menu[0][1] #[0][1] means 3.00
    
    if(item == menu[1][0])
        price = menu[1][1]
        
    if(item == menu[2][0])
        price = menu[2][1]



calculate order total
    total = quantity * price


if total more than 10, add 10% discount
    if(total > 10):
        new_total = total * 0.9
    else:
        new_total = total


print the result to the user
    print(you ordered {quantity} of {item}, total price is {new_total})

"""

item = input(f"Enter order: ")
quantity = int(input(f"Quantity: "))

#We are checking if the item ordered by the user matches something we have on the menu
if(item == menu[0][0]): #[0][0] means coffee
    price = menu[0][1] #[0][1] means 3.00

if(item == menu[1][0]):
    price = menu[1][1]
    
if(item == menu[2][0]):
    price = menu[2][1]
    
#calculate order total
total = quantity * price


#if total more than 10, add 10% discount
if(total > 10):
    new_total = total * 0.9
else:
    new_total = total


#print the result to the user
print(f"you ordered {quantity} of {item}, total price is {new_total}")