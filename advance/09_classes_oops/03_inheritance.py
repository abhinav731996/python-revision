# Inheritance:-
# it allow a class to inherit attributes & method form another class(parent)

class Vehicle:
    def __init__(self, name):
        self.name = name

    def drive(self):
        print(f"{self.name} is driving")

class Bike(Vehicle):
    def wheelie(self):
        print(f"{self.name} is doing wheelie")


obj = Bike("Rs457")
obj.drive()
obj.wheelie()