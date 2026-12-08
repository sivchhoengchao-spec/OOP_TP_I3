class MobilePhone:

    def __init__(self, brand, model, battery):
        self.__brand = brand
        self.__model = model
        self.__battery = battery

    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_battery(self):
        return self.__battery
    
    def charge(self, amount):

        self.original_battery = self.__battery
        if amount > 0:
            if  self.__battery + amount <=100:
                self.__battery += amount
                self.__charging = +amount
                print("Charging successful!")
            else:
                self.__battery = 100
                print("Cannot charge beyond 100%!")
        else:
            print("Amount must be greater than 0")
    
    def use_battery(self, amount):

        if amount > 0 and amount <= 100:
            self.__battery -= amount
            
        else:
            print("Not enough battery!")

    def __str__(self):
       
        return( f"\nBrand: {self.__brand}"
                f"\nModel: {self.__model}" 
                f"\norigin: {self.original_battery}%"
                f"\n\ncharging: {self.__charging}%"
                f"\nNew Battery: {self.__battery}%"
                 )  
    
mobile1 = MobilePhone("Apple", "iPhone 13", 80)

mobile1.use_battery(30)
mobile1.charge(15)


print(mobile1)
