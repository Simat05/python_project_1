# Simple Grocery Cart Checkout

# Step 1: Predefined grocery dictionary
groceries = {
    "apple": 8.0,
    "banana": 5.0,
    "bread": 20.0,
    "milk": 25.0,
    "egg": 2.5,
    "rice": 40.0,
    "sugar": 30.0
}

# Step 2: Display available items
print("=== Welcome to Simple Grocery Store ===")
print("Available items and prices:")
for item, price in groceries.items():
    print(f"- {item.title():10} : {price:.2f} Birr")

# Step 3: Initialize an empty cart
cart = {}

# Step 4: Input loop
while True:
    choice = input("\nEnter item name to add (or type 'checkout' to finish): ").strip().lower()

    if choice == "checkout":
        break

    # Check if item exists
    if choice not in groceries:
        print(" Item not found! Please choose from the list.")
        continue

    # Ask for quantity
    try:
        qty = int(input(f"Enter quantity for {choice.title()}: "))
        if qty <= 0:
            print(" Quantity must be greater than zero.")
            continue
    except ValueError:
        print(" Please enter a valid number for quantity.")
        continue

    # Add to cart or update quantity
    if choice in cart:
        cart[choice] += qty
    else:
        cart[choice] = qty

    print(f" Added {qty} x {choice.title()} to your cart.")

# Step 5: Checkout and print final bill
print("\n========== FINAL BILL ==========")

if cart:
    total_cost = 0
    for item, qty in cart.items():
        price = groceries[item]
        subtotal = price * qty
        total_cost += subtotal
        print(f"{item.title():10} x {qty:<3} @ {price:>6.2f} = {subtotal:>7.2f} Birr")

    print("--------------------------------")
    print(f"TOTAL AMOUNT: {total_cost:.2f} Birr")
else:
    print("No items in cart.")

print("================================")
print("Thank you for shopping with us! ")
