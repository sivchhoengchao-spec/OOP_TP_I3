class Device:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def get_info(self):
        return f"Brand: {self.brand}\nPrice: ${self.price}"

class Computer(Device):
    def __init__(self, brand, price, processor, ram):
        super().__init__(brand, price)
        self.processor = processor
        self.ram = ram

    def get_info(self):
        return f"{super().get_info()}\nProcessor: {self.processor}\nRAM: {self.ram}GB"

class laptop(Computer):
    def __init__(self, brand, price, processor, ram, battery, weight):
        super().__init__(brand, price, processor, ram)
        self.battery_life = battery
        self.weight = weight

    def get_info(self):
        return f"{super().get_info()}\nBattery Life: {self.battery_life} hours\nWeight: {self.weight} kg"


laptop1 = laptop("Dell", 1200, "Intel Core i7", 16, 8, 2.5)
print(laptop1.get_info())