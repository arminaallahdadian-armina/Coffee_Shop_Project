from Menu import show_menu
from Order import add_order, show_orders
from Billing import calculate_total, print_invoice


def main():

    while True:

        print("\n" + "=" * 50)
        print("              WELCOME TO COFFEE HOUSE")
        print("=" * 50)

        print("1. Display Cafe Menu")
        print("2. Add New Order")
        print("3. Show Orders")
        print("4. Calculate Total")
        print("5. Print Invoice")
        print("6. Exit")

        print("=" * 50)

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            show_menu()

        elif choice == "2":
            add_order()

        elif choice == "3":
            show_orders()

        elif choice == "4":
            total = calculate_total()
            print(f"\nTotal Amount: {total:,} Toman")

        elif choice == "5":
            print_invoice()

        elif choice == "6":
            print("\nThank you for visiting COFFEE HOUSE!")
            print("Have a wonderful day!")
            break

        else:
            print("\nInvalid choice! Please try again.")


main()
