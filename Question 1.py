# Base class
class Vehicle:
    def start_engine(self):
        print("Starting the vehicle engine...")


# Subclass: Car
class Car(Vehicle):
    def start_engine(self):
        print("Car engine started with key ignition.")


# Subclass: Bike
class Bike(Vehicle):
    def start_engine(self):
        print("Bike engine started with kick start.")


# Example usage
vehicles = [Car(), Bike()]
for v in vehicles:
    v.start_engine()
