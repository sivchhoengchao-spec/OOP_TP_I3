
class Product:

    def __init__(self, name, price, product_id):
        self.name = name
        self.price = price
        self.product_id = product_id


class Customer:

    def __init__(self, name, email):
        self.name = name
        self.email = email


class ShoppingCart:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"{product.name} added to cart!")

    def remove_product(self, product_id):

        for product in self.products:
            if product.product_id == product_id:
                self.products.remove(product)
                print(f"{product.name} removed from cart!")
                return

        print("Product not found!")

    def calculate_total(self):

        total = 0

        for product in self.products:
            total += product.price

        return total


class Order:

    def __init__(self, customer, cart):
        self.customer = customer
        self.products = cart.products.copy()
        self.total_price = cart.calculate_total()

    def display_order(self):

        print("\n========== ORDER DETAILS ==========")
        print(f"Customer: {self.customer.name}")
        print(f"Email: {self.customer.email}")

        print("\nProducts:")

        for product in self.products:
            print(f"{product.name} - ${product.price:.2f}")

        print("-----------------------------------")
        print(f"Total Price: ${self.total_price:.2f}")
        print("===================================")


product1 = Product("Laptop", 800, "P001")
product2 = Product("Mouse", 20, "P002")
product3 = Product("Keyboard", 50, "P003")

customer1 = Customer("Chao", "chao@gmail.com")

cart = ShoppingCart()

cart.add_product(product1)
cart.add_product(product2)
cart.add_product(product3)

cart.remove_product("P002")

print("\nCart Total: $", cart.calculate_total())

order1 = Order(customer1, cart)

order1.display_order()
