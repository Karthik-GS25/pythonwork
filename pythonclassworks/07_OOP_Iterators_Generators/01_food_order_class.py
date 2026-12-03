# 01 food order class
# Demonstrate the classroom concept with a small example.

class FoodOrder:
    # FOOD_MENU = ["Pizza", "Burger", "Pasta", "Salad"]  # class variable

    def __init__(self, customer_name, food_item, quantity): # instance variables
        self.customer_name = customer_name
        self.food_item = food_item
        self.quantity = quantity

    def display_order(self):
        print(f"Customer Name: {self.customer_name}")
        print(f"Food Item: {self.food_item}")
        print(f"Quantity: {self.quantity}")

order1 = FoodOrder("Alice", "Pizza", 2)
order2 = FoodOrder("Bob", "Burger", 1)

print("Order 1 Details:")
order1.display_order()

print("\nOrder 2 Details:")
order2.display_order()
