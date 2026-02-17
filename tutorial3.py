class ShoppingCart:
    store_name = 'Online Bazaar'
    tax_rate = 0.08
    def __init__(self, costomer_name):
        self.costomer_name = costomer_name
        self.items = []

    def add_item(self, item_name, price):
        if price <= 0:
            print("Invalid price. Must be greater than 0")
        else:
            self.items.append({"name": item_name, "price": price})
            print(f"Added {item_name} (${price}) to cart")
    def remove_item(self, item_name):
        item_index = None
        for i, item in enumerate(self.items):
            if item['name'] == item_name:
                item_index = i
                break
        if item_index != None:
            self.items.pop(item_index)
            print(f"Removed {item_name} from cart")
        else:
            print(f"Item '{item_name}' not found in cart")
    def get_subtotal(self):
        sum_price = 0
        for item in self.items:
            sum_price += item['price']
        return sum_price
    def get_total(self):
        subtotal = self.get_subtotal()
        return subtotal + (subtotal * ShoppingCart.tax_rate)
    def display_cart(self):
        print(f"Cart for {self.costomer_name} at {self.store_name}:")
        for item in self.items:
            print(f" - {item['name']}: ${item['price']}")

        print(f'Subtotal: ${self.get_subtotal()}')
        print(f'Total: ${self.get_total()}')

dil_cart = ShoppingCart('Dilshod')
dil_cart.add_item('Laptop', 999.99)
dil_cart.add_item('Mouse', 25.50)
dil_cart.add_item('Keyboard', 75.00)     
dil_cart.remove_item('Mouse')
dil_cart.display_cart()
print(dil_cart.get_subtotal())
print(dil_cart.get_total())
    
