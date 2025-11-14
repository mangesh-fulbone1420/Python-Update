
class Abc:
    college_name ="Trinity Academy of Engineering"
    def __init__(self,name,lname,marks):
        self.name = name
        self.lname = lname
        self.marks = marks
        print("Have an Constructor")

s1 = Abc("Ganesha","Swami",94)
print(s1.name, s1.lname, s1.marks)


s2 = Abc("Shiva","Shankar",99)
print(s2.name, s2.lname, s2.marks)

s3 = Abc("Rutuja","Koli", 98)
print(s3.name, s3.lname, s3.marks)
print(s3.college_name)