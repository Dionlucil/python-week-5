# Activity 2: Polymorphism Challenge 

class Vehicle:
    def move(self):
        print("The vehicle moves in some way.")

class Car(Vehicle):
    def move(self):
        print(" The car is driving on the road.")

class Plane(Vehicle):
    def move(self):
        print(" The plane is flying in the sky.")

class Boat(Vehicle):
    def move(self):
        print("The boat is sailing on water.")

# --- Demonstration ---
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()   # Polymorphism: same method name, different behavior
