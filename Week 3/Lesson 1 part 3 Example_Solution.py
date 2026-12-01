"""Example solution for the Simple Stock Check exam question.

Psuedo-Code:
START
    CREATE list of products

    ASK user for category
    ASK user for low-stock threshold

    SET total_value = 0
    CREATE empty list low_stock_names

    FOR each product in products
        GET name, quantity, price, category
        
        IF product category matches chosen category THEN

            product_value = quantity * price
            total_value = total_value + product_value

            IF quantity < threshold THEN
                ADD name to low_stock_names
            END IF

        END IF

    END FOR-loop

    PRINT "Total stock value:", total_value
    PRINT "Products below threshold:"

    FOR each name in low_stock_names
        PRINT name
    END FOR-loop
END


"""

products = [
    ["Notebook", 12, 3.50, "Stationery"],
    ["Pen", 5, 1.25, "Stationery"],
    ["Mug", 8, 7.00, "Kitchen"],
    ["Plate", 20, 4.50, "Kitchen"],
    ["Folder", 3, 2.00, "Stationery"],
]


def calculate_category_value(products, category):
    total = 0
    for product in products:
        if product[3].lower() == category.lower():
            total += product[1] * product[2]
    return total


def find_low_stock(products, threshold):
    low_stock = []
    for product in products:
        if product[1] < threshold:
            low_stock.append(product[0])
    return low_stock


category = input("Category to check: ")
threshold = int(input("Low-stock threshold: "))

category_value = calculate_category_value(products, category)
low_stock = find_low_stock(products, threshold)

print(f"Stock value for {category}: ${category_value:.2f}")
print(f"Products below {threshold} units: {low_stock}")
