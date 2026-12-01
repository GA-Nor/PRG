"""Example solution: Simple Cafe Order.

Pseudocode:
START
    CREATE menu list
    ASK user for item name
    ASK user for quantity

    SET order_total = 0

    FOR each item in menu
        IF item name matches chosen name THEN
            SET order_total = item price * quantity
        END IF
    END FOR-loop

    IF order_total = 0 THEN
        PRINT "Item not found"
    ELSE
        IF order_total >= 10 THEN
            SET final_total = order_total - 10% discount
        ELSE
            SET final_total = order_total
        END IF
        PRINT final_total
    END IF
END

"""

menu = [
    ["Coffee", 3.00],
    ["Sandwich", 6.00],
    ["Cake", 4.00],
]


def calculate_order_total(menu, item_name, quantity):
    for item in menu:
        if item[0].lower() == item_name.lower():
            return item[1] * quantity
    return None


def apply_discount(total):
    if total >= 10:
        return total * 0.90
    return total


item_name = input("Choose an item (Coffee, Sandwich, Cake): ")
quantity = int(input("Quantity: "))

order_total = calculate_order_total(menu, item_name, quantity)

if order_total is None:
    print("That item is not on the menu.")
else:
    final_total = apply_discount(order_total)
    print(f"Order total before discount: ${order_total:.2f}")
    print(f"Final total: ${final_total:.2f}")
