#basic class and object
#creat a car class with attributes like brand and model. then creat an instance of this class

class car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        
        
        
my_car = car("Toyota","Corolla")
print(my_car.brand)
print(my_car.model)


my_new_car = car("tata","safari")
print(my_new_car.model)
        