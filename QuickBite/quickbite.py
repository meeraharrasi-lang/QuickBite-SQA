customer_name = input("Enter customer name: ")
number_of_items = int(input("Enter number of food items: "))

total = 0

for i in range(number_of_items):
    print("Item", i + 1)

    item_price = float(input("Enter item price: "))
    quantity = int(input("Enter quantity: "))

    if item_price > 0 and quantity > 0:
        total += item_price * quantity
    else:
        print("Invalid item details")

if total > 0:
    print("Total:", total, "OMR")

    payment_method = input("Choose payment method (Cash or Card): ")

    if payment_method.lower() in ["cash", "card"]:
        print("Order confirmed")
    else:
        print("Invalid payment method")
else:
    print("No valid items in the order")
    