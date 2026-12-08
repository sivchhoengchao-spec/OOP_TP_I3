class Product:

    def __init__ (self,name,price,quantity):

        self.__name = name
        self.__price = price
        self.__quantity = quantity

    def get_name(self):
        return self.__name
    
    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def set_price(self, new_price):
        
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be greater than 0")

    def set_quantity(self, new_quantity):

        if new_quantity > 0:
            self.__quantity = new_quantity
        else:
            print("Quantity must be greater than 0")

    def add_stock(self, quantity):

        if quantity > 0:
            self.__quantity += quantity
        else:
            print("Quantity must be greater than 0")

    def remove_stock(self, quantity):

        if quantity > 0 and quantity <= self.__quantity:
            self.__quantity -= quantity
        else:
            print("Invalid quantity. Please enter a valid amount.")

    def total_values(self):

        return self.__price * self.__quantity

    def display_info(self):
        return (f"Name: {self.__name}\n"
                 f"Price: {self.__price}$\n"
                 f"Quantity: {self.__quantity}\n"
                 f"Total Value: {self.total_values()}$")

product1 = Product("Laptop", 1000, 5)
product2 = Product("Smartphone", 500, 10)
product3 = Product("Headphones", 100, 20)

product1.add_stock(3)
product2.remove_stock(2)

print("====================display_info==========================")
for product in [product1, product2, product3]:
    print(f"\n{product.display_info()}")
         


    