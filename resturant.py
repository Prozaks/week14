
class Restaurant:
    def __init__(self, name, menu):
        self.name = name
        self.menu = menu
        self.orders = []

    def show_menu(self):
        print(f"\n--- {self.name} Menu ---")
        for item, price in self.menu.items():
            print(f"{item}: ${price}")

    def take_order(self, table, item):
        if item in self.menu:
            self.orders.append((table, item, self.menu[item]))
            print(f"Table {table} ordered {item}")
        else:
            print(f"Sorry, {item} is not available.")

    def show_orders(self):
        print("\n--- Orders ---")
        for table, item, price in self.orders:
            print(f"Table {table} -> {item} ({price})")

    def show_bill(self, table):
        print(f"\nBill for Table {table}:")
        total = 0
        for t, item, price in self.orders:
            if t == table:
                print(f"{item}: {price}")
                total += price
        print(f"Total = {total}")


# ==== Example Run ====
menu = {"Rice": 5, "Chicken": 8, "Salad": 4}
my_restaurant = Restaurant("Eat Well", menu)

my_restaurant.show_menu()
my_restaurant.take_order(1, "Rice")
my_restaurant.take_order(2, "Chicken")
my_restaurant.take_order(1, "Salad")
my_restaurant.take_order(3, "Pizza")  # not in menu

my_restaurant.show_orders()
my_restaurant.show_bill(1)


    