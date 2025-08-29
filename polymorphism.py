# Base class
class Vehicle:
    def move(self):
        pass  # This will be overridden by subclasses

# Child class: Car
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

# Child class: Plane
class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Child class: Boat
class Boat(Vehicle):
    def move(self):
        print("Sailing ⛴️")

# Function demonstrating polymorphism
def start_journey(vehicle):
    vehicle.move()  # Calls the appropriate move() method based on the object

# Creating objects
my_car = Car()
my_plane = Plane()
my_boat = Boat()

# Using polymorphism
start_journey(my_car)    # Driving 🚗
start_journey(my_plane)  # Flying ✈️
start_journey(my_boat)   # Sailing ⛴️
