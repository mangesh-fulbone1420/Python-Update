
class Car:

    def __init__(self):
        self.acc = False
        self.brk= False
        self.cltch= False

    def start (self):
        self.cltch=True
        self.acc=True
        print("Car Started")

obj1 = Car()
obj1.start()
