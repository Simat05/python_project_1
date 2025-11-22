# Vending Machine Program

# Step 1: Create a dictionary of items
menu = {
    1: ("Chips", 15.0),
    2: ("Chocolate Bar", 25.0),
    3: ("Cookies", 20.0),
    4: ("Soda", 18.0),
    5: ("Water", 10.0),
    6: ("Juice", 22.0)
}

# Step 2: Display the menu
print("=== Welcome to the Vending Machine ===")
print("Available items:")
for number, (item, price) in menu.items():
    print(f"{number}. {item:15} - {price:.2f} Birr")

# Step 3: Initialize list for selected items
selected_items = []

# Step 4: Take user input in a loop
while True:
    choice = input("\nEnter item number to buy (or type 'done' to finish): ").strip().lower()

    if choice == "done":
        break

    # Validate input
    if not choice.isdigit():
        print(" Please enter a valid item number.")
        continue

    choice = int(choice)

    if choice in menu:
        selected_items.append(menu[choice])
        print(f" Added {menu[choice][0]} ({menu[choice][1]:.2f} Birr)")
    else:
        print(" Invalid item number. Try again.")

# Step 5: Print receipt
print("\n===== RECEIPT =====")
if selected_items:
    total = sum(price for _, price in selected_items)
    for item, price in selected_items:
        print(f"{item:15} - {price:.2f} Birr")
    print("----------------------------")
    print(f"TOTAL:           {total:.2f} Birr")
else:
    print("No items selected.")

print("==============================")
print("Thank you for using our Vending Machine!")
