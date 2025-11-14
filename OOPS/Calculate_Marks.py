class Student:
    def __init__(self, name,marks   ):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum=0
        for i in self.marks:
            sum += i
        print("Hello",self.name,"Your average marks is ",sum/5)

       



s1 = Student("Ganesha",[99,95,94,92,97])
s1.get_avg()

s1.name ="Swami"
s1.get_avg()

