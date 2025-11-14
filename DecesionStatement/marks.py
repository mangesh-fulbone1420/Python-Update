#Student class Grade provide the grade of student based on the marks obtained by student.

mark =int (input("Enter Your Marks :"))
if mark >=90 and mark <=100:
    print("Your Grade is A+")
elif mark >=80 and mark < 90:
    print("Your Grade is A")
elif mark >=70  and mark < 80:
    print("Your Grade is B+")
elif mark >=70 and mark < 70:
    print("Your Grade is B")
elif mark >=60 and mark < 70:
    print("Your Grade is C+")
elif mark >=50 and mark < 60:
    print("Your Grade is C")
else:
    print("Your Grade is D")
