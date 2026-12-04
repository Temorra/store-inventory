inventory = {
    "water": {"price": 1000, "stock": 20},
    "ramen": {"price": 1500, "stock": 10},
}

def show_items():
    for name, info in inventory.items():
        print(f"{name}: {info['price']} won, {info['stock']} left")

show_items()