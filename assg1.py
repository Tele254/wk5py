# Smartphone class with attributes, methods, and inheritance

class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"Device: {self.brand} {self.model}"


class Smartphone(Device):  # Inherits from Device
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.battery = battery

    def call(self, number):
        return f"Calling {number}..."

    def charge(self, amount):
        self.battery += amount
        return f"Battery charged to {self.battery}%"

    def info(self):  # Polymorphism: override parent method
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}%"


# Example usage
phone1 = Smartphone("Samsung", "Galaxy S21", 128, 50)
print(phone1.info())
print(phone1.call("+123456789"))
print(phone1.charge(20))
