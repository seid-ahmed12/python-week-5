# Parent class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.__storage = storage     # Encapsulated (private) attribute
        self.battery = battery

    def info(self):
        return f"{self.brand} {self.model} with {self.__storage}GB storage and {self.battery}mAh battery"

    def charge(self, amount):
        self.battery += amount
        print(f"{self.model} charged by {amount}mAh. Current battery: {self.battery}mAh")

    # Encapsulation example: getter for private storage attribute
    def get_storage(self):
        return self.__storage

# Child class: GamingPhone inherits Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    # Polymorphism example: override info method
    def info(self):
        return f"{self.brand} {self.model} (Gaming Phone) with {self.get_storage()}GB storage, {self.battery}mAh battery, Cooling: {self.cooling_system}"

    def boost_performance(self):
        print(f"{self.model} is boosting performance using {self.cooling_system} system!")

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", 128, 4000)
phone2 = GamingPhone("Asus", "ROG Phone 7", 256, 6000, "Advanced Cooling")

# Using methods
print(phone1.info())
phone1.charge(500)

print(phone2.info())
phone2.boost_performance()
phone2.charge(1000)
