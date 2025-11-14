from inventory import Inventory

def main():
    inventory = Inventory()

    while True:
        print("\n--- Medicine Stock Management System ---")
        print("1. Add Medicine")
        print("2. Update Quantity")
        print("3. Remove Medicine")
        print("4. Search Medicine")
        print("5. View All Medicines")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Medicine Name: ")
            qty = int(input("Quantity: "))
            price = float(input("Price per unit: "))
            inventory.add_medicine(name, qty, price)

        elif choice == "2":
            name = input("Medicine Name: ")
            qty = int(input("New Quantity: "))
            inventory.update_quantity(name, qty)

        elif choice == "3":
            name = input("Medicine Name: ")
            inventory.remove_medicine(name)

        elif choice == "4":
            name = input("Medicine Name: ")
            inventory.search_medicine(name)

        elif choice == "5":
            inventory.view_all()

        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
