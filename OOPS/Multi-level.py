
class car:
    color = "Orange"
    @staticmethod
    def start ():
        print("car Started")
    @staticmethod
    def Stop():
        print("Car Stopped")  
class ToyotaCar(car):
    def __init__(self,name):
        self.name=name
        print("CAr name Is : ",self.name)
class Fortuner (ToyotaCar):
    def __init__(self,type)  :
        self.type=type
        print("Car Type is :",self.type)          
obj =Fortuner("Diseal")
obj.start()
obj.Stop()
print(obj.color)