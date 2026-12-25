from Menu import menu

orders = []


def add_order():
    product_name = input("\nEnter product name: ").strip()

    product_price = None

    for category, products in menu.items():
        if product_name in products:
            product_price = products[product_name]
            break

    if product_price is None:
        print("\nSorry! This product is not available.")
        return

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("\nQuantity must be greater than zero.")
        return

    orders.append({
        "name": product_name,
        "price": product_price,
        "quantity": quantity
    })

    print(f"\n{quantity} x {product_name} added successfully!")


def show_orders():
    if not orders:
        print("\nNo orders have been placed yet.")
        return

    print("\n" + "=" * 50)
    print("                 YOUR ORDERS")
    print("=" * 50)

    for order in orders:
        print(
            f"{order['name']:<25} "
            f"Price: {order['price']:,} | "
            f"Quantity: {order['quantity']}"
        )

    print("=" * 50)
