import json
import os

inventory = {
    "water": {"price": 1000, "stock": 20},
    "ramen": {"price": 1500, "stock": 10},
}

FILE_NAME = "inventory.json"

# Load saved inventory if the file exists
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        inventory = json.load(file)

def save_inventory():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=4)

def show_items():
    for name, info in inventory.items():
        print(f"{name}: {info['price']} won, {info['stock']} left")

# Sell an item if there is enough stock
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

# Add a new item to the inventory
def add_item(name, price, stock):
    if name == "":
        print("Name cannot be empty.")
        return
    if name in inventory:
        print(f"{name} already exists.")
        return
    if price <= 0:
        print("Price must be more than 0.")
        return
    inventory[name] = {"price": price, "stock": stock}
    print(f"Added new item: {name}.")

# Remove an item from the inventory
def remove_item(name):
    if name not in inventory:
        print(f"Sorry, we don't sell {name}.")
        return

    confirm = input(f"Remove {name}? (y/n): ").strip().lower()
    if confirm != "y":
        print("Cancelled.")
        return

    del inventory[name]
    print(f"Removed {name}.")

# Main menu: repeats until the user chooses 5
while True:
    print("\n1. Show  2. Sell  3. Restock  4. Add item  5. Remove item  6. Quit")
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
        name = input("New item name: ").strip().lower()
        price = input("Price: ")
        stock = input("Stock: ")
        if not price.isdecimal() or not stock.isdecimal():
            print("Please enter whole numbers.")
            continue
        add_item(name, int(price), int(stock))
    elif choice == "5":
        name = input("Item to remove: ").strip().lower()
        remove_item(name)
    elif choice == "6":
        save_inventory()
        break
    else:
        print("Please choose 1-6.")