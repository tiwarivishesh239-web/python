#class method and self
#add a method to car class that displays the full name of car(brand and model)


class car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        
    def full_name(self):
        return f"{self.brand} {self.model}"        
        
        
my_car = car("Toyota","Corolla")
print(my_car.brand)
print(my_car.model)
print(my_car.full_name())


my_new_car = car("tata","safari")
print(my_new_car.model)
        