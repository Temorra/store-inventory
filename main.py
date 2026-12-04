inventory = {
    "water": {"price": 1000, "stock": 20},
    "ramen": {"price": 1500, "stock": 10},
}

def show_items():
    for name, info in inventory.items():
        print(f"{name}: {info['price']} won, {info['stock']} left")

def sell_item(name, amount):
    if name not in inventory:
        print(f"Sorry, we don't sell {name}.")
        return

    if amount <= 0:
        print("Amount must be more than 0.")
        return

    if amount > inventory[name]["stock"]:
        print(f"Not enough {name} in stock.")
        return

    inventory[name]["stock"] -= amount
    total = inventory[name]["price"] * amount
    print(f"Sold {amount} {name} for {total} won.")

def restock_item(name, amount):
    if name not in inventory:
        print(f"Sorry, we don't sell {name}.")
        return

    if amount <= 0:
        print("Amount must be more than 0.")
        return

    inventory[name]["stock"] += amount
    print(f"Added {amount} {name}.")

while True:
    print("\n1. Show  2. Sell  3. Restock  4. Quit")
    choice = input("Choose: ")

    if choice == "1":
        show_items()
    elif choice in ("2", "3"):
        name = input("Item name: ").strip().lower()
        amount = input("Amount: ")
        if not amount.isdecimal():
            print("Please enter a whole number.")
            continue
        if choice == "2":
            sell_item(name, int(amount))
        else:
            restock_item(name, int(amount))
    elif choice == "4":
        break
    else:
        print("Please choose 1-4.")