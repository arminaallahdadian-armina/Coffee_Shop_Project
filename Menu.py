# Coffee Shop Menu

menu = {
    "HOT DRINKS": {
        "French Coffee": 80000,
        "Espresso": 65000,
        "Matcha": 130000,
        "Cappuccino": 110000,
        "Mocha": 130000,
        "Latte": 120000,
        "Americano": 90000,
        "Hot Chocolate": 120000
    },

    "COLD DRINKS": {
        "Iced Coffee": 110000,
        "Iced Latte": 130000,
        "Iced Matcha": 140000,
        "Smoothie": 150000,
        "Chocolate Milkshake": 150000,
        "Strawberry Milkshake": 150000,
        "Saffron Syrup": 80000,
        "Sour Cherry Syrup": 75000
    },

    "TEA & HERBAL INFUSIONS": {
        "Black Tea": 50000,
        "Green Tea": 60000,
        "Borage Tea": 80000,
        "Chamomile Tea": 75000,
        "Mint Tea": 70000
    },

    "CAKES & DESSERTS": {
        "Chocolate Cake": 140000,
        "Cheesecake": 160000,
        "Red Velvet Cake": 150000,
        "Carrot Cake": 130000,
        "Brownie": 120000,
        "Tiramisu": 170000
    }
}


def show_menu():
    print("\n" + "=" * 50)
    print("          COFFEE HOUSE")
    print("       Fresh Coffee, Sweet Moments")
    print("=" * 50)

    for category, products in menu.items():
        print(f"\n       {category}")
        print("-" * 50)

        for product, price in products.items():
            print(f"  {product:<30} {price:>10,} Toman")

    print("\n" + "=" * 50)
    print("       THANK YOU FOR VISITING!")
    print("=" * 50)
