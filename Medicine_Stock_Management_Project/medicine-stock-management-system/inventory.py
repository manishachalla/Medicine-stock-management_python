class Inventory:
    def __init__(self):
        self.medicines = {}

    def add_medicine(self, name, quantity, price):
        if name in self.medicines:
            print("Medicine already exists! Updating quantity.")
            self.medicines[name]["quantity"] += quantity
        else:
            self.medicines[name] = {"quantity": quantity, "price": price}
        print("Medicine added successfully!")

    def update_quantity(self, name, quantity):
        if name in self.medicines:
            self.medicines[name]["quantity"] = quantity
            print("Quantity updated!")
        else:
            print("Medicine not found!")

    def remove_medicine(self, name):
        if name in self.medicines:
            del self.medicines[name]
            print("Medicine removed!")
        else:
            print("Medicine not found!")

    def search_medicine(self, name):
        if name in self.medicines:
            print("Medicine Found:")
            print(f"Name: {name}")
            print(f"Quantity: {self.medicines[name]['quantity']}")
            print(f"Price: {self.medicines[name]['price']}")
        else:
            print("Medicine not found!")

    def view_all(self):
        if not self.medicines:
            print("No medicines available!")
            return

        print("\n--- Available Medicines ---")
        for name, info in self.medicines.items():
            print(f"{name} | Qty: {info['quantity']} | Price: {info['price']}")
