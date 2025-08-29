# Week 5 Assignment: Polymorphism in Python
# Create classes for different vehicles/animals with the same action: move()

class Car:
    def move(self):
        print("🚗 Driving on the road!")

class Plane:
    def move(self):
        print("✈️ Flying in the sky!")

class Boat:
    def move(self):
        print("⛵ Sailing on the water!")

class Bicycle:
    def move(self):
        print("🚴 Riding on the track!")


# Using polymorphism
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for vehicle in vehicles:
    vehicle.move()
