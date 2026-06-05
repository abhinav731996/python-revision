
class Car: 
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def start(self):
        print(f"{self.brand} {self.model} is starting")


my_car = Car("Toyota", "Fortuner")
my_car.start()

