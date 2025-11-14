
class car:
    color = "Orange"
    @staticmethod
    def start ():
        print("Car Started")

    @staticmethod
    def stop ():
        print("Car Stopped")    

class ToyotaCar(car):
    def __init__(self,name):
        self.name=name
        print("Car Name Is : ",self.name) 


car1= ToyotaCar("Toyota Fortuner")
car2= ToyotaCar("toyota Innova")

print(car1.color) 